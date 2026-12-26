from functools import lru_cache
from ..core import config
from ..extraction.extraction import profile
from ..preprocessing.preprocessing import clean, redact

@lru_cache(maxsize=1)
def model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(config.MODEL_NAME)

def embed(text, prefix=""):
    words = clean(text).split() or ["empty"]
    n = config.CHUNK_WORDS
    chunks = [prefix + " ".join(words[i:i + n]) for i in range(0, len(words), n - 30)]
    return model().encode(chunks, normalize_embeddings=True)

def rank(jd: str, resumes: dict, top_n: int):
    jd_vecs, jd_info = embed(jd, config.QUERY_PREFIX), profile(jd)
    results = []
    for filename, raw in resumes.items():
        text = redact(raw)
        info = profile(text)
        # cosine similarity: best resume chunk for each JD chunk
        semantic = float((jd_vecs @ embed(text).T).max(axis=1).mean())
        matched = sorted(jd_info["skills"] & info["skills"])
        missing = sorted(jd_info["skills"] - info["skills"])
        score = max(semantic, 0)
        if jd_info["skills"]:
            coverage = len(matched) / len(jd_info["skills"])
            score = config.SEMANTIC_WEIGHT * score + config.SKILL_WEIGHT * coverage
        reason = (f"Matches {len(matched)} of {len(jd_info['skills'])} listed skills"
                  + (f" ({', '.join(matched[:6])})" if matched else "")
                  + f"; about {info['years']} years of experience"
                  + (f" against {jd_info['years']} asked" if jd_info["years"] else "")
                  + f"; text similarity {semantic:.2f}.")
        results.append({"file": filename, "score": round(score * 100, 1), "reason": reason,
                        "matched": matched, "missing": missing, "education": info["education"],
                        "titles": info["titles"]})
    results.sort(key=lambda r: r["score"], reverse=True)
    return results[:top_n]

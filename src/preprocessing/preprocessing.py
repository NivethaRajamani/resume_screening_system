import re
from ..extraction.extraction import TITLE, skills
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

PERSONAL = re.compile(r"^\s*(name|gender|sex|age|date of birth|dob|marital status|nationality|religion|address)\b.*$", re.I | re.M)
CONTACT = re.compile(r"\S+@\S+|https?://\S+|www\.\S+|linkedin\.com\S*|github\.com\S*|\+?\d[\d ()-]{8,}\d")
PRONOUNS = {"he", "she", "him", "her", "his", "hers", "mr", "mrs", "ms"}

def redact(text: str) -> str:
    """Drop personal details from a resume. Assumes a short first line is the name."""
    lines = text.strip().split("\n")
    first = lines[0].split()
    if 0 < len(first) <= 4 and all(w.replace(".", "").isalpha() for w in first) \
            and not TITLE.search(lines[0]) and not skills(lines[0]):
        lines = lines[1:]
    return CONTACT.sub(" ", PERSONAL.sub(" ", "\n".join(lines)))

def clean(text: str) -> str:
    """Same steps for the JD and every resume: lowercase, tokenise, drop stopwords."""
    tokens = re.findall(r"[a-z0-9+#]+(?:[.\-/'][a-z0-9+#]+)*", text.lower())
    return " ".join(t for t in tokens if t not in ENGLISH_STOP_WORDS and t not in PRONOUNS)

MODEL_NAME = "BAAI/bge-small-en-v1.5"
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
SEMANTIC_WEIGHT, SKILL_WEIGHT = 0.7, 0.3
CHUNK_WORDS = 220  # keeps chunks within the model's 512-token limit
MAX_BYTES = 5 * 1024 * 1024
# canonical skill -> other spellings
SKILLS = {
    "python": [], "java": [], "javascript": ["js"], "typescript": [], "c++": [], "c#": [],
    "sql": [], "react": ["reactjs", "react.js"], "node.js": ["nodejs"], "spring boot": ["springboot"],
    "machine learning": ["ml"], "deep learning": [], "nlp": ["natural language processing"],
    "generative ai": ["genai", "gen ai"], "llm": ["llms", "large language models"],
    "rag": ["retrieval augmented generation", "retrieval-augmented generation"],
    "pytorch": [], "tensorflow": [], "scikit-learn": ["sklearn"], "pandas": [], "numpy": [],
    "spacy": [], "hugging face": ["huggingface"], "transformers": [], "fastapi": [], "flask": [],
    "django": [], "rest api": ["rest apis", "restful api", "restful apis"], "microservices": [],
    "aws": ["amazon web services"], "azure": [], "gcp": ["google cloud"], "docker": [],
    "kubernetes": ["k8s"], "git": [], "linux": [], "spark": [], "postgresql": ["postgres"],
    "mysql": [], "mongodb": [], "vector database": ["pgvector", "faiss", "pinecone"],
    "power bi": [], "tableau": [], "excel": [],
}

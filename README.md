# Resume Screening System

## Run
    python -m venv .venv
    .venv\Scripts\activate      # macOS/Linux: source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn src.main:app --reload
Open http://127.0.0.1:8000. Tests: `pip install pytest httpx`, then `python -m pytest`.

## Report
Flow: parsing -> redaction -> cleaning -> extraction -> BGE embeddings -> cosine similarity -> ranking.

- `bge-small-en-v1.5`: small, CPU-friendly sentence embeddings. Its subword tokenizer handles unseen words; an alias list maps variants such as JS to JavaScript.
- Long documents are chunked so text past 512 tokens is not lost.
- Score = 70% semantic similarity + 30% listed-skill coverage (100% semantic if the JD lists no known skill). The weights are a chosen starting point, not tuned.
- Fairness: the name line, contact details, labelled personal fields and pronouns are removed before scoring. File names are shown but not scored.

## Limitations
Name removal and experience, title and education extraction are rule-based and can miss cases. Only listed skills are highlighted. Scanned PDFs need OCR. Scores rank candidates; they are not hiring probabilities. Accuracy has not been measured on labelled data.

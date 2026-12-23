# CareerLens AI — Resume Intelligence & Job Matching Platform

An original, local-first prototype that analyses a resume against a target job description, identifies skills and potential gaps, audits achievement statements for evidence, and creates an interview-preparation outline.

## Features
- PDF, DOCX, TXT and Markdown resume text extraction.
- Skill extraction using an editable, category-based taxonomy.
- Explainable job matching using TF-IDF cosine similarity and explicit skill coverage.
- Achievement audit for action verbs and quantified evidence.
- Conservative resume wording and STAR interview prompts.
- Downloadable JSON and Markdown reports.
- Streamlit interface; no paid API key or external LLM required.

## Tech stack
Python · Streamlit · scikit-learn (TF-IDF) · pandas · Plotly · pypdf · python-docx

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Try sample data
Upload `sample_data/sample_resume.txt` and paste the contents of `sample_data/sample_job_description.txt`.

## Matching methodology
The displayed indicative score is calculated as:

`100 × (0.65 × TF-IDF cosine similarity + 0.35 × explicit JD skill coverage)`

This is a transparent heuristic, not a statistically validated hiring probability. Skill extraction is limited to the taxonomy in `src/core.py`; extend it for new domains. Resume audit flags statements for human review and does not verify claims against external evidence. The STAR output is a prompt scaffold, not an automatically verified interview answer.

## Privacy and limitations
Documents are processed in the running app session and are not sent to a third-party model by this application. Do not upload confidential or sensitive information to a public deployment. Scanned PDFs require OCR before upload. No candidate should be screened or rejected solely on this score; review outputs for bias and errors.

## Project ownership and truthful representation
This package is an original implementation prepared as a portfolio prototype. Before listing it as a completed personal project, run it yourself, understand the code, test it on your own materials, make meaningful changes, and be prepared to explain design choices and limitations. Do not claim usage, accuracy, user counts, or performance metrics that you have not measured.

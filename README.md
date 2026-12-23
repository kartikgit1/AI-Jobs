#  CareerLens AI – Resume Intelligence & Job Matching Platform

An AI-assisted resume analysis platform that evaluates candidate profiles against job descriptions, identifies skill gaps, audits achievement statements, and generates structured interview preparation reports.

CareerLens AI combines Natural Language Processing (NLP), text similarity analysis, and explainable scoring to make resume evaluation more structured and transparent.

##  Key Features

### 1. Resume Parsing & Skill Extraction
- Extracts text from PDF, DOCX, TXT, and Markdown files.
- Identifies skills across Analytics, Programming, Machine Learning, Business, and Tools categories.
- Generates a structured candidate skill inventory.

### 2. Job Description Matching
- Compares candidate resumes against target job descriptions.
- Uses TF-IDF vectorization and cosine similarity.
- Calculates explicit skill coverage.
- Generates an indicative compatibility score.
- Identifies matched skills and potential skill gaps.

### 3. Achievement Auditing
- Evaluates resume statements for action-oriented language.
- Identifies quantified evidence and measurable outcomes.
- Flags achievements requiring stronger supporting evidence.
- Provides suggestions for improving resume statements without inventing metrics.

### 4. Interview Preparation
- Generates structured STAR (Situation, Task, Action, Result) interview outlines.
- Helps candidates prepare explanations around their existing achievements.
- Provides conservative resume wording suggestions.

### 5. Interactive Analytics & Reporting
- Streamlit-based interactive dashboard.
- Visualizes job-description skill coverage.
- Exports analysis reports in JSON and Markdown formats.

##  Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| NLP & Text Processing | Scikit-learn, TF-IDF |
| Machine Learning | Cosine Similarity |
| Data Analysis | Pandas |
| Visualization | Plotly |
| Application Framework | Streamlit |
| Document Processing | PyPDF, python-docx |

##  Matching Methodology

CareerLens AI uses a hybrid scoring approach combining textual similarity and explicit skill coverage.

**Overall Match Score:**

`100 × (0.65 × TF-IDF Similarity + 0.35 × Skill Coverage)`

Where:

- **TF-IDF Similarity:** Measures textual similarity between the resume and job description using cosine similarity.
- **Skill Coverage:** Measures the proportion of identified job-description skills explicitly present in the resume.

This approach provides an explainable, indicative matching score rather than a statistically validated hiring probability.

##  Project Structure

```text
careerlens_ai/
│
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── src/
│   ├── __init__.py
│   └── core.py
│
├── sample_data/
│   ├── sample_resume.txt
│   └── sample_job_description.txt
│
└── tests/
    └── test_core.py
```

##  Installation & Setup

**1. Clone the repository**

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd careerlens_ai
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Launch the application**

```bash
streamlit run app.py
```

The application will open in your browser.

##  Running Tests

Execute the unit tests using:

```bash
python -m unittest discover -s tests -v
```

##  Sample Workflow

1. Upload a candidate resume.
2. Paste the target job description.
3. Review extracted skills and candidate skill inventory.
4. Analyse the indicative job-match score.
5. Identify matched skills and potential skill gaps.
6. Audit achievement statements.
7. Generate STAR-based interview preparation outlines.
8. Export the analysis report.

Sample inputs are available in the `sample_data/` directory.

##  Privacy & Limitations

- Resume processing is performed locally within the running application.
- No external LLM API or paid API key is required.
- Scanned PDFs require OCR before text extraction.
- Skill extraction depends on the predefined skill taxonomy and can be extended.
- Matching scores are heuristic indicators, not validated recruitment predictions.
- Achievement auditing flags statements for human review; it does not independently verify claims.

The platform is intended as a decision-support tool and should not be used as the sole basis for recruitment or candidate rejection.

##  Future Enhancements

- Semantic resume matching using Sentence Transformers.
- LLM-powered resume recommendations and contextual feedback.
- Advanced candidate ranking and explainability.
- Power BI integration for recruitment analytics.
- Larger labelled datasets for matching evaluation.
- Multi-resume comparison and batch candidate screening.

##  Author

**Kartik Mittal**  
B.Tech – Metallurgical and Materials Engineering  
Indian Institute of Technology, Ropar

---

*CareerLens AI – Making resume evaluation more structured, explainable, and data-driven.*

## Project ownership and truthful representation
This package is an original implementation prepared as a portfolio prototype. Before listing it as a completed personal project, run it yourself, understand the code, test it on your own materials, make meaningful changes, and be prepared to explain design choices and limitations. Do not claim usage, accuracy, user counts, or performance metrics that you have not measured.

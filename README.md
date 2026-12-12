```
# 🤖 Agentic Resume Analyzer &amp; Evaluator

An automated, 2-step candidate evaluation platform powered by **Google Gemini 2.5 Flash**, **Pydantic (v2)**, and **Streamlit**. Built entirely in Python with zero frontend boilerplate, this application parses unstructured `.pdf` and `.docx` resumes, extracts candidate data into strict JSON schemas, and evaluates alignment against job descriptions in seconds.

---

## 🌟 Key Features

* **2-Step Agentic Architecture:**
  * **Step 1 (Extractor Agent):** Extracts candidate facts (skills, work history, education, certifications) into a strict `CandidateFactsSchema`.
  * **Step 2 (Evaluator Agent):** Compares extracted facts against the Job Description rubric to generate fit scores, matched/missing skill breakdowns, gap analysis, and interview questions via `ResumeEvaluationSchema`.
* **Guaranteed Structured Outputs:** Leverages Gemini 2.5 Flash's native `response_schema` enforcement to eliminate JSON parsing errors.
* **30-Second Interviewer Test:** Includes a one-click **"Load Sample Resume &amp; JD"** button so hiring managers can evaluate the application instantly without uploading files.
* **Document Parsing:** Supports fast extraction from `.pdf` (PyMuPDF) and `.docx` (`python-docx`).
* **100% Free Stack:** Uses Google AI Studio free tier and Streamlit Community Cloud hosting.

---

## 🛠️ Tech Stack

* **Frontend &amp; UI:** [Streamlit](https://streamlit.io/)
* **LLM &amp; SDK:** [Google AI Studio](https://aistudio.google.com/) (`google-genai` SDK, `gemini-2.5-flash`)
* **Schema Validation:** [Pydantic v2](https://docs.pydantic.dev/) (`pydantic&gt;=2.0`)
* **Document Parsers:** PyMuPDF (`fitz`), `python-docx`
* **Version Control &amp; Hosting:** GitHub, Streamlit Community Cloud

---

## 📂 Project Architecture

```text
resume-evaluator/
├── .streamlit/
│   └── secrets.toml          # Local secrets file (ignored by Git)
├── .gitignore                # Ignores venv/ and secrets.toml
├── requirements.txt          # Python dependencies
├── parser.py                 # PDF &amp; DOCX text extraction functions
├── schemas.py                # Pydantic extraction &amp; evaluation schemas
├── analyzer.py              # 2-step Gemini API agentic engine
└── app.py                    # Streamlit interactive UI &amp; state logic

```

---

## 🚀 Local Quickstart

### 1\. Prerequisites

* Python 3.10+
* A free Gemini API key from [Google AI Studio](https://www.google.com/url?sa=E&amp;q=https%3A%2F%2Faistudio.google.com%2F)

### 2\. Setup Project &amp; Environment

```
# Clone the repository
git clone https://github.com/your-username/resume-evaluator.git
cd resume-evaluator

# Create and activate virtual environment
python -m venv venv

# On macOS/Linux:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

```

### 3\. Configure API Key

Create a `.streamlit/secrets.toml` file in the project root:

```
GEMINI_API_KEY = "YOUR_ACTUAL_GEMINI_API_KEY"

```

### 4\. Launch Application

```
streamlit run app.py
```

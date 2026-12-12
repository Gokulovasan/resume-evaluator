"""Streamlit UI for the Agentic Resume Analyzer & Evaluator."""
import streamlit as st

from analyzer import AnalysisError, evaluate_candidate, extract_facts
from parser import DocumentParseError, extract_text
from schemas import CandidateFactsSchema, ResumeEvaluationSchema

SAMPLE_RESUME = """Alex Doe - Software Engineer
Experience
Backend Developer, Acme Labs (Jan 2023 - Present)
- Built REST APIs in Python and FastAPI serving 2M requests/day
- Cut p95 latency 40% with Redis caching and PostgreSQL index tuning
- Shipped an internal LLM document-search tool used by 60 employees
Junior Developer, Nimbus Soft (Jun 2021 - Dec 2022)
- Maintained Django services; raised test coverage from 35% to 80%
Skills: Python, FastAPI, Django, PostgreSQL, Redis, Docker, Git, pytest
Education: B.E. Computer Science, 2021
Certifications: AWS Certified Cloud Practitioner"""

SAMPLE_JD = """Senior Python AI Engineer
Requirements: 4+ years of Python; FastAPI; LLM application development
(RAG, agents, structured outputs); vector databases; Docker and Kubernetes;
AWS; CI/CD.
Nice to have: PostgreSQL, observability, mentoring experience."""


def load_sample() -> None:
    """Button callback: runs before widgets are drawn, so state updates apply."""
    st.session_state.jd = SAMPLE_JD
    st.session_state.use_sample = True
    st.session_state.upload_key += 1  # clears any uploaded file
    st.session_state.pop("result", None)


def clear_result() -> None:
    st.session_state.pop("result", None)


def on_upload() -> None:
    st.session_state.use_sample = False
    clear_result()


def show_results(facts: CandidateFactsSchema, ev: ResumeEvaluationSchema) -> None:
    st.divider()
    st.metric("Match score", f"{ev.overall_score}/100", border=True)
    st.progress(ev.overall_score / 100)
    box = st.success if ev.overall_score >= 75 else st.warning if ev.overall_score >= 50 else st.error
    box(ev.summary_verdict)

    for column, title, items in zip(
        st.columns(2),
        ("Matched skills", "Missing critical skills"),
        (ev.matched_skills, ev.missing_critical_skills),
    ):
        with column:
            st.subheader(title)
            st.markdown("\n".join(f"- {s}" for s in items) or "None")

    st.subheader("Experience gap analysis")
    st.write(ev.experience_gap_analysis)
    with st.expander("Suggested interview questions"):
        for number, question in enumerate(ev.suggested_interview_questions, 1):
            st.markdown(f"{number}. {question}")
    with st.expander("Extracted candidate facts"):
        st.json(facts.model_dump())


def main() -> None:
    st.set_page_config(page_title="Resume Evaluator", page_icon="📄", layout="wide")
    st.session_state.setdefault("upload_key", 0)
    st.session_state.setdefault("use_sample", False)

    st.title("Agentic Resume Analyzer")
    st.button("Load Sample Resume & JD", on_click=load_sample)

    left, right = st.columns(2)
    with left:
        upload = st.file_uploader(
            "Resume (PDF or DOCX)",
            type=["pdf", "docx"],
            key=f"upload_{st.session_state.upload_key}",
            on_change=on_upload,
        )
        if st.session_state.use_sample and upload is None:
            st.info("Using the sample resume.")
            with st.expander("View sample resume"):
                st.text(SAMPLE_RESUME)
    with right:
        jd = st.text_area("Job description", height=220, key="jd", on_change=clear_result)

    if st.button("Evaluate candidate", type="primary"):
        clear_result()
        if upload is None and not st.session_state.use_sample:
            st.warning("Upload a resume or load the sample.")
        elif not jd.strip():
            st.warning("Paste a job description.")
        else:
            try:
                resume = extract_text(upload.name, upload.getvalue()) if upload else SAMPLE_RESUME
                with st.spinner("Extracting candidate facts..."):
                    facts = extract_facts(resume)
                with st.spinner("Evaluating against rubric..."):
                    evaluation = evaluate_candidate(facts, jd)
                st.session_state.result = (facts, evaluation)
            except (DocumentParseError, AnalysisError) as exc:
                st.error(str(exc))

    if "result" in st.session_state:
        show_results(*st.session_state.result)


if __name__ == "__main__":
    main()

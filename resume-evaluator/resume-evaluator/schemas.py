"""Structured output contracts for the two agents."""
from pydantic import BaseModel, Field


class WorkExperience(BaseModel):
    title: str
    company: str
    start_date: str = Field(description="As written; empty if absent")
    end_date: str = Field(description="As written, or 'Present'; empty if absent")
    responsibilities: list[str]


class Education(BaseModel):
    degree: str
    institution: str
    year: str = Field(description="Empty if absent")


class CandidateFactsSchema(BaseModel):
    """Extractor agent output. Personal identifiers are deliberately omitted."""

    professional_summary: str
    total_years_experience: float = Field(ge=0, description="Professional experience only")
    work_history: list[WorkExperience]
    skills: list[str]
    education: list[Education]
    certifications: list[str]
    projects: list[str]
    key_achievements: list[str]


class ResumeEvaluationSchema(BaseModel):
    """Evaluator agent output."""

    overall_score: int = Field(ge=0, le=100)
    summary_verdict: str
    matched_skills: list[str]
    missing_critical_skills: list[str]
    experience_gap_analysis: str
    suggested_interview_questions: list[str]

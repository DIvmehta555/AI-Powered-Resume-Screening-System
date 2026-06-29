from pydantic import BaseModel
from typing import Optional, List

class AnalyzeRequest(BaseModel):
    job_title: str
    experience_level: str  # internship, entry, mid, senior
    job_description: Optional[str] = None

class ScoreBreakdown(BaseModel):
    skill_match: float
    experience_match: float
    education_match: float
    keyword_coverage: float
    formatting_score: float
    grammar_score: float

class AnalyzeResponse(BaseModel):
    overall_score: float
    score_breakdown: ScoreBreakdown
    skill_match_percent: float
    experience_match_percent: float
    education_match_percent: float
    formatting_score: float
    keyword_coverage: float
    action_verbs_quality: str
    grammar_quality: str
    resume_length: str
    missing_sections: List[str]
    missing_keywords: List[str]
    matched_skills: List[str]
    suggestions: List[str]
    interview_probability: float
    recommendation: str
    suitability: str

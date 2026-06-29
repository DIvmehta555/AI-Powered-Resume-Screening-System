from typing import Dict, List, Tuple


# Scoring weights (must sum to 1.0)
WEIGHTS = {
    "skill_match": 0.35,
    "experience_match": 0.20,
    "education_match": 0.15,
    "keyword_coverage": 0.15,
    "formatting": 0.08,
    "grammar": 0.07,
}


def calculate_ats_score(
    skill_match_score: float,
    experience_match_score: float,
    education_match_score: float,
    keyword_coverage_score: float,
    formatting_score: float,
    grammar_score: float,
) -> Tuple[float, Dict]:
    """
    Calculate the overall ATS score using weighted formula.
    Returns (overall_score, breakdown_dict)
    """
    weighted_score = (
        skill_match_score * WEIGHTS["skill_match"] +
        experience_match_score * WEIGHTS["experience_match"] +
        education_match_score * WEIGHTS["education_match"] +
        keyword_coverage_score * WEIGHTS["keyword_coverage"] +
        formatting_score * WEIGHTS["formatting"] +
        grammar_score * WEIGHTS["grammar"]
    )
    
    overall = round(min(100, max(0, weighted_score)), 1)
    
    breakdown = {
        "skill_match": round(skill_match_score, 1),
        "experience_match": round(experience_match_score, 1),
        "education_match": round(education_match_score, 1),
        "keyword_coverage": round(keyword_coverage_score, 1),
        "formatting_score": round(formatting_score, 1),
        "grammar_score": round(grammar_score, 1),
    }
    
    return overall, breakdown


def estimate_interview_probability(ats_score: float, experience_match: float) -> float:
    """
    Estimate interview probability based on ATS score and experience match.
    Uses a sigmoid-like function.
    """
    # Base probability from ATS score
    base = (ats_score - 40) / 60  # Normalize: 40 = 0%, 100 = 100%
    base = max(0, min(1, base))
    
    # Experience match modifier
    exp_modifier = (experience_match - 50) / 100
    
    probability = (base + exp_modifier) * 0.5 + base * 0.5
    probability = max(5, min(95, probability * 100))
    
    return round(probability, 1)


def get_recommendation(ats_score: float, job_title: str, experience_level: str) -> Tuple[str, str]:
    """
    Generate a recommendation label and suitability statement.
    Returns (recommendation, suitability)
    """
    level_display = {
        "internship": "Internship",
        "entry": "Entry Level",
        "mid": "Mid Level",
        "senior": "Senior"
    }.get(experience_level, experience_level.title())
    
    if ats_score >= 85:
        return "Excellent Resume", f"Highly suitable for {level_display} {job_title.title()}"
    elif ats_score >= 70:
        return "Good Resume", f"Suitable for {level_display} {job_title.title()}"
    elif ats_score >= 55:
        return "Average Resume", f"May qualify for {level_display} {job_title.title()} with improvements"
    elif ats_score >= 40:
        return "Below Average Resume", f"Needs significant improvement for {level_display} {job_title.title()}"
    else:
        return "Poor Resume", f"Not suitable yet for {level_display} {job_title.title()} — major revamp needed"


def generate_suggestions(
    matched_skills: List[str],
    missing_skills: List[str],
    missing_sections: List[str],
    action_verb_quality: str,
    grammar_quality: str,
    resume_length: str,
    experience_level: str,
    ats_score: float,
) -> List[str]:
    """
    Generate targeted improvement suggestions based on analysis results.
    """
    suggestions = []
    
    # Missing skills
    if missing_skills:
        top_missing = missing_skills[:4]
        suggestions.append(f"Add these in-demand skills: {', '.join(top_missing)}")
    
    # Missing sections
    for section in missing_sections[:3]:
        if section == "Projects":
            suggestions.append("Add a Projects section with 2-3 relevant projects including tech stack and impact")
        elif section == "Summary":
            suggestions.append("Add a professional Summary or Objective section at the top of your resume")
        elif section == "Certifications":
            suggestions.append("Add relevant certifications (AWS, Google Cloud, Coursera, etc.) to boost credibility")
        elif section == "Achievements":
            suggestions.append("Add an Achievements section with measurable accomplishments (e.g., 'Reduced API latency by 40%')")
        elif section == "Skills":
            suggestions.append("Add a dedicated Skills section listing your technical competencies")
    
    # Action verbs
    if action_verb_quality in ["Poor", "Average"]:
        suggestions.append("Use stronger action verbs: 'Developed', 'Architected', 'Optimized', 'Delivered', 'Led'")
    
    # Grammar
    if grammar_quality in ["Poor", "Needs Work"]:
        suggestions.append("Improve grammar and consistency — start each bullet point with a capital letter and action verb")
    
    # Resume length
    if resume_length == "Too Short":
        suggestions.append("Expand your resume — add more detail to your experiences, projects, and skills")
    elif resume_length in ["Too Long", "Slightly long"]:
        suggestions.append("Trim your resume to 1-2 pages — remove outdated or irrelevant experience")
    
    # Level-specific suggestions
    if experience_level in ["mid", "senior"] and ats_score < 70:
        suggestions.append("Quantify your achievements with metrics (%, $, users, requests/sec) to demonstrate impact")
    
    if experience_level in ["entry", "internship"] and ats_score < 70:
        suggestions.append("Include personal or academic projects that demonstrate practical application of your skills")
    
    # ATS optimization
    if ats_score < 75:
        suggestions.append("Tailor your resume keywords to match the job description — use exact skill names listed in JDs")
    
    # Cloud skills for most roles
    if "AWS" in missing_skills or "Docker" in missing_skills:
        suggestions.append("Add cloud/DevOps skills (Docker, AWS, CI/CD) as they are expected in most engineering roles")
    
    # Generic good practices
    if len(suggestions) < 4:
        suggestions.append("Add measurable achievements to each experience bullet point")
        suggestions.append("Include LinkedIn profile and GitHub portfolio URL in your contact section")
    
    return suggestions[:8]  # Cap at 8 suggestions

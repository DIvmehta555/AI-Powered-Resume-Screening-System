import os
import shutil
import uuid
from fastapi import APIRouter, File, Form, UploadFile, HTTPException
from fastapi.responses import JSONResponse

from app.services.resume_parser import (
    parse_resume, get_missing_sections, analyze_formatting, get_resume_length_feedback
)
from app.services.nlp_processor import (
    extract_skills, calculate_experience_match,
    calculate_education_match, calculate_keyword_coverage,
    analyze_action_verbs, analyze_grammar
)
from app.services.jd_parser import get_job_description, parse_custom_jd, get_all_keywords
from app.services.ats_scorer import (
    calculate_ats_score, estimate_interview_probability,
    get_recommendation, generate_suggestions
)
from app.services.ai_suggestions import get_ai_suggestions

router = APIRouter()

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED_EXTENSIONS = {'.pdf', '.docx', '.doc'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB


@router.post("/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_title: str = Form(...),
    experience_level: str = Form(...),
    job_description: str = Form(default=""),
):
    """
    Main endpoint: Analyze a resume against a job description.
    """
    # Validate file type
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type '{ext}'. Only PDF and DOCX are supported."
        )
    
    # Save uploaded file temporarily
    temp_filename = f"{uuid.uuid4().hex}{ext}"
    temp_path = os.path.join(UPLOAD_DIR, temp_filename)
    
    try:
        with open(temp_path, "wb") as buffer:
            content = await file.read()
            
            # Check file size
            if len(content) > MAX_FILE_SIZE:
                raise HTTPException(status_code=400, detail="File too large. Maximum size is 10MB.")
            
            buffer.write(content)
        
        # ─── STEP 1: Parse Resume ───────────────────────────────────────────
        resume_data = parse_resume(temp_path)
        raw_text = resume_data["raw_text"]
        
        if len(raw_text.strip()) < 50:
            raise HTTPException(
                status_code=422,
                detail="Could not extract enough text from the resume. Please ensure it is not image-based."
            )
        
        # ─── STEP 2: Get Job Description ────────────────────────────────────
        if job_description and len(job_description.strip()) > 100:
            jd = parse_custom_jd(job_description)
        else:
            jd = get_job_description(job_title, experience_level)
        
        if not jd:
            jd = get_job_description("software engineer", "entry")
        
        # ─── STEP 3: Extract Skills ─────────────────────────────────────────
        required_skills = jd.get("required_skills", [])
        preferred_skills = jd.get("preferred_skills", [])
        all_jd_skills = required_skills + preferred_skills
        
        matched_skills, missing_required = extract_skills(raw_text, required_skills)
        _, missing_preferred = extract_skills(raw_text, preferred_skills)
        
        # Combined missing keywords (required first, then preferred)
        missing_keywords = missing_required[:6] + missing_preferred[:4]
        
        # ─── STEP 4: Calculate Individual Scores ────────────────────────────
        # Skill match score
        skill_match_score = (len(matched_skills) / max(len(required_skills), 1)) * 100
        skill_match_score = min(100, skill_match_score)
        
        # Experience match score
        experience_match_score = calculate_experience_match(raw_text, experience_level)
        
        # Education match score
        education_match_score = calculate_education_match(
            raw_text, jd.get("education", ["Computer Science", "Bachelor"])
        )
        
        # Keyword coverage
        all_keywords = get_all_keywords(jd)
        keyword_coverage_score, kw_matched, kw_missing = calculate_keyword_coverage(raw_text, all_keywords)
        
        # Formatting score
        formatting_score = analyze_formatting(resume_data)
        
        # Grammar & action verbs
        action_verb_quality, action_verb_score = analyze_action_verbs(raw_text)
        grammar_quality, grammar_score = analyze_grammar(raw_text)
        
        # Combined grammar/action score
        combined_grammar_score = (action_verb_score + grammar_score) / 2
        
        # ─── STEP 5: Calculate ATS Score ────────────────────────────────────
        overall_score, breakdown = calculate_ats_score(
            skill_match_score=skill_match_score,
            experience_match_score=experience_match_score,
            education_match_score=education_match_score,
            keyword_coverage_score=keyword_coverage_score,
            formatting_score=formatting_score,
            grammar_score=combined_grammar_score,
        )
        
        # ─── STEP 6: Detect Missing Sections ────────────────────────────────
        found_sections = resume_data["sections"]
        missing_sections = get_missing_sections(found_sections, experience_level)
        
        # Resume length feedback
        resume_length = get_resume_length_feedback(resume_data["word_count"])
        
        # ─── STEP 7: Generate Suggestions ───────────────────────────────────
        rule_suggestions = generate_suggestions(
            matched_skills=matched_skills,
            missing_skills=missing_required,
            missing_sections=missing_sections,
            action_verb_quality=action_verb_quality,
            grammar_quality=grammar_quality,
            resume_length=resume_length,
            experience_level=experience_level,
            ats_score=overall_score,
        )
        
        # Try AI suggestions (falls back to rule-based if no API key)
        final_suggestions = get_ai_suggestions(
            resume_text=raw_text,
            job_title=job_title,
            experience_level=experience_level,
            missing_skills=missing_required,
            ats_score=overall_score,
            rule_based_suggestions=rule_suggestions,
        )
        
        # ─── STEP 8: Final Output ────────────────────────────────────────────
        interview_probability = estimate_interview_probability(overall_score, experience_match_score)
        recommendation, suitability = get_recommendation(overall_score, job_title, experience_level)
        
        return JSONResponse(content={
            "overall_score": overall_score,
            "score_breakdown": breakdown,
            "skill_match_percent": round(skill_match_score, 1),
            "experience_match_percent": round(experience_match_score, 1),
            "education_match_percent": round(education_match_score, 1),
            "formatting_score": round(formatting_score, 1),
            "keyword_coverage": round(keyword_coverage_score, 1),
            "action_verbs_quality": action_verb_quality,
            "grammar_quality": grammar_quality,
            "resume_length": resume_length,
            "missing_sections": missing_sections[:5],
            "missing_keywords": missing_keywords[:10],
            "matched_skills": matched_skills[:12],
            "suggestions": final_suggestions,
            "interview_probability": interview_probability,
            "recommendation": recommendation,
            "suitability": suitability,
        })
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
    finally:
        # Clean up temp file
        if os.path.exists(temp_path):
            os.remove(temp_path)

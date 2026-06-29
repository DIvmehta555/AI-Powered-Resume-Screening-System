import os
import google.generativeai as genai
from typing import List, Optional

def get_ai_suggestions(
    resume_text: str,
    job_title: str,
    experience_level: str,
    missing_skills: List[str],
    ats_score: float,
    rule_based_suggestions: List[str],
) -> List[str]:
    """
    Generate AI-powered suggestions using Google Gemini API.
    Falls back to rule-based suggestions if API is unavailable.
    """
    api_key = os.getenv("GEMINI_API_KEY", "")
    
    if not api_key or api_key == "your-gemini-api-key-here":
        return rule_based_suggestions
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        
        # Truncate resume text for token efficiency
        resume_excerpt = resume_text[:3000] if len(resume_text) > 3000 else resume_text
        
        prompt = f"""You are an expert HR recruiter and ATS optimization specialist. 
        
I have a resume for a {experience_level} {job_title} position.

RESUME TEXT (excerpt):
{resume_excerpt}

CURRENT ATS SCORE: {ats_score}/100

TOP MISSING SKILLS: {', '.join(missing_skills[:5]) if missing_skills else 'None identified'}

Please provide exactly 6 specific, actionable resume improvement suggestions as a numbered list.
Focus on:
1. Missing technical skills to add
2. How to improve bullet points with measurable impact
3. ATS keyword optimization
4. Section improvements
5. Action verb strengthening
6. Overall presentation

Keep each suggestion under 100 words. Be specific, not generic.
Format: Just the numbered list, no extra text."""
        
        response = model.generate_content(prompt)
        ai_text = response.text.strip()
        
        # Parse numbered list
        lines = ai_text.split('\n')
        suggestions = []
        for line in lines:
            line = line.strip()
            # Remove numbering
            import re
            cleaned = re.sub(r'^[\d]+[.\)]\s*', '', line)
            if cleaned and len(cleaned) > 20:
                suggestions.append(cleaned)
        
        if suggestions:
            return suggestions[:6]
        else:
            return rule_based_suggestions
            
    except Exception as e:
        print(f"Gemini API error: {e}")
        return rule_based_suggestions

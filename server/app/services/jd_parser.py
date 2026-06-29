import json
import os
from typing import Dict, List, Optional

# Load job descriptions
_jd_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'job_descriptions.json')

def _load_jd() -> Dict:
    with open(_jd_path, 'r') as f:
        return json.load(f)

_JD_DATABASE = _load_jd()


def get_job_description(job_title: str, experience_level: str) -> Optional[Dict]:
    """
    Fetch job description from built-in database.
    Returns None if not found.
    """
    job_title_lower = job_title.lower().strip()
    exp_lower = experience_level.lower().strip()
    
    # Map experience level aliases
    level_map = {
        "internship": "internship",
        "intern": "internship",
        "entry level": "entry",
        "entry": "entry",
        "junior": "entry",
        "mid level": "mid",
        "mid": "mid",
        "intermediate": "mid",
        "senior": "senior",
        "senior level": "senior",
        "lead": "senior",
        "principal": "senior",
    }
    
    exp_normalized = level_map.get(exp_lower, "entry")
    
    # Find best matching job title
    best_match = None
    for db_title in _JD_DATABASE.keys():
        if db_title in job_title_lower or job_title_lower in db_title:
            best_match = db_title
            break
    
    # Fuzzy match: check for keyword overlap
    if not best_match:
        job_words = set(job_title_lower.split())
        for db_title in _JD_DATABASE.keys():
            db_words = set(db_title.split())
            if job_words & db_words:  # Non-empty intersection
                best_match = db_title
                break
    
    # Default to "software engineer" if no match
    if not best_match:
        best_match = "software engineer"
    
    jd = _JD_DATABASE[best_match]
    
    # Try the requested level, fall back to "entry"
    if exp_normalized in jd:
        return jd[exp_normalized]
    elif "entry" in jd:
        return jd["entry"]
    else:
        # Return first available level
        return list(jd.values())[0]


def get_all_keywords(jd: Dict) -> List[str]:
    """Get all keywords from a job description (required + preferred)."""
    keywords = []
    keywords.extend(jd.get("required_skills", []))
    keywords.extend(jd.get("preferred_skills", []))
    keywords.extend(jd.get("experience_keywords", []))
    return list(set(keywords))


def parse_custom_jd(jd_text: str) -> Dict:
    """
    Parse a custom job description provided by the user.
    Extract skills and keywords from raw text.
    """
    from app.services.nlp_processor import TECH_SKILLS
    import re
    
    text_lower = jd_text.lower()
    
    # Extract tech skills mentioned in JD
    found_skills = []
    for skill in TECH_SKILLS:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill)
    
    # Extract experience requirements
    exp_patterns = [
        r'(\d+)\+?\s+years?\s+(?:of\s+)?experience',
        r'(\d+)[-–](\d+)\s+years?',
    ]
    exp_years = []
    for pattern in exp_patterns:
        matches = re.findall(pattern, text_lower)
        for m in matches:
            if isinstance(m, tuple):
                exp_years.append(int(m[0]))
            else:
                exp_years.append(int(m))
    
    return {
        "required_skills": found_skills[:15],  # Top 15
        "preferred_skills": found_skills[15:25] if len(found_skills) > 15 else [],
        "education": ["Bachelor", "Computer Science"],
        "experience_keywords": ["developed", "built", "implemented"],
        "responsibilities": [],
        "min_years": min(exp_years) if exp_years else None,
    }

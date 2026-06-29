import re
import string
from typing import List, Dict, Tuple

# Comprehensive skills database
TECH_SKILLS = [
    # Programming Languages
    "Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "C", "Go", "Rust",
    "Ruby", "PHP", "Swift", "Kotlin", "Scala", "R", "MATLAB", "Dart", "Perl",
    # Web Frontend
    "React", "Angular", "Vue.js", "Vue", "Next.js", "Nuxt.js", "HTML", "CSS",
    "SASS", "SCSS", "Bootstrap", "TailwindCSS", "Tailwind", "jQuery", "Redux",
    "Webpack", "Vite", "Framer Motion", "Three.js", "D3.js",
    # Web Backend
    "Node.js", "Express.js", "Express", "Django", "Flask", "FastAPI", "Spring Boot",
    "Spring", "Laravel", "Ruby on Rails", "Rails", "ASP.NET", "NestJS", "Koa",
    # Databases
    "SQL", "MySQL", "PostgreSQL", "MongoDB", "SQLite", "Oracle", "Redis",
    "Cassandra", "DynamoDB", "Elasticsearch", "Firebase", "Supabase",
    "Neo4j", "InfluxDB", "CouchDB",
    # Cloud & DevOps
    "AWS", "GCP", "Azure", "Docker", "Kubernetes", "Terraform", "Ansible",
    "Jenkins", "GitHub Actions", "GitLab CI", "CircleCI", "Travis CI",
    "Nginx", "Apache", "Linux", "Bash", "Shell scripting",
    # AI/ML
    "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "scikit-learn",
    "Keras", "XGBoost", "LightGBM", "NLP", "Computer Vision", "OpenCV",
    "Transformers", "BERT", "GPT", "LLM", "Hugging Face", "FAISS", "spaCy",
    "NLTK", "pandas", "NumPy", "matplotlib", "seaborn", "Jupyter",
    "MLflow", "Airflow", "Spark", "Hadoop", "Databricks", "Kafka",
    # Tools & Version Control
    "Git", "GitHub", "GitLab", "Bitbucket", "Jira", "Confluence", "Figma",
    "Postman", "Swagger", "VS Code", "IntelliJ", "Eclipse", "Linux",
    # Concepts
    "REST API", "GraphQL", "Microservices", "CI/CD", "Agile", "Scrum",
    "DevOps", "MLOps", "System Design", "OOP", "Data Structures", "Algorithms",
    "Design Patterns", "SOLID", "TDD", "BDD", "Blockchain", "IoT",
    # Mobile
    "React Native", "Flutter", "Android", "iOS", "Xcode", "Android Studio",
]

# Action verbs for resume quality
STRONG_ACTION_VERBS = [
    "developed", "built", "designed", "implemented", "created", "architected",
    "optimized", "improved", "reduced", "increased", "led", "managed", "mentored",
    "delivered", "deployed", "automated", "integrated", "engineered", "launched",
    "collaborated", "contributed", "established", "streamlined", "accelerated",
    "transformed", "spearheaded", "pioneered", "orchestrated", "revamped",
    "scaled", "trained", "achieved", "coordinated", "enhanced", "generated",
]

WEAK_ACTION_VERBS = [
    "helped", "assisted", "worked on", "participated", "was responsible",
    "tried", "attempted", "did", "made", "used", "handled",
]

GRAMMAR_INDICATORS = [
    # Signs of good grammar
    ".",  # Proper sentence endings
]


def extract_skills(text: str, job_skills: List[str]) -> Tuple[List[str], List[str]]:
    """
    Extract skills from resume text and compare with job required skills.
    Returns (matched_skills, missing_skills)
    """
    text_lower = text.lower()
    
    # Extract all tech skills found in resume
    found_in_resume = []
    for skill in TECH_SKILLS:
        # Use word boundary matching
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            found_in_resume.append(skill)
    
    # Match against job required skills
    matched = []
    missing = []
    
    for skill in job_skills:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text_lower):
            matched.append(skill)
        else:
            missing.append(skill)
    
    return matched, missing


def extract_experience_years(text: str) -> float:
    """Estimate years of experience from resume text."""
    # Look for explicit years mentioned
    patterns = [
        r'(\d+)\+?\s+years?\s+(?:of\s+)?experience',
        r'experience\s+(?:of\s+)?(\d+)\+?\s+years?',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text.lower())
        if match:
            return float(match.group(1))
    
    # Count job entries as proxy
    job_patterns = [
        r'(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\s+\d{4}',
        r'\d{4}\s*[-–]\s*(?:\d{4}|present|current)',
    ]
    
    job_entries = 0
    for pattern in job_patterns:
        matches = re.findall(pattern, text.lower())
        job_entries = max(job_entries, len(matches) // 2)
    
    return float(job_entries)


def analyze_action_verbs(text: str) -> Tuple[str, float]:
    """Analyze the quality of action verbs used."""
    text_lower = text.lower()
    
    strong_count = sum(1 for verb in STRONG_ACTION_VERBS if verb in text_lower)
    weak_count = sum(1 for verb in WEAK_ACTION_VERBS if verb in text_lower)
    
    if strong_count >= 8:
        return "Excellent", 100.0
    elif strong_count >= 5:
        return "Good", 80.0
    elif strong_count >= 3:
        return "Average", 60.0
    else:
        return "Poor", 40.0


def analyze_grammar(text: str) -> Tuple[str, float]:
    """Basic grammar quality analysis."""
    lines = [l.strip() for l in text.split('\n') if l.strip()]
    
    # Check for bullet points vs proper sentences
    bullet_lines = sum(1 for l in lines if l.startswith(('•', '-', '*', '–', '→')))
    
    # Check for consistent capitalization
    caps_issues = 0
    for line in lines[:20]:  # Check first 20 lines
        if len(line) > 3 and not line[0].isupper():
            caps_issues += 1
    
    # Check average line length (too short = fragments, too long = walls of text)
    avg_line_len = sum(len(l) for l in lines) / max(len(lines), 1)
    
    score = 100.0
    if caps_issues > 5:
        score -= 20
    if avg_line_len < 20:
        score -= 10
    if avg_line_len > 200:
        score -= 15
    
    if score >= 85:
        return "Excellent", score
    elif score >= 70:
        return "Good", score
    elif score >= 55:
        return "Average", score
    else:
        return "Needs Work", score


def extract_education_info(text: str) -> Dict:
    """Extract education information from resume."""
    text_lower = text.lower()
    
    degree_levels = {
        "phd": ["phd", "ph.d", "doctor of philosophy", "doctorate"],
        "master": ["master", "m.tech", "m.e.", "mba", "msc", "ms in", "m.s."],
        "bachelor": ["bachelor", "b.tech", "b.e.", "bsc", "b.sc", "b.s.", "be in", "b.e in"],
        "diploma": ["diploma", "associate"],
    }
    
    found_degree = None
    for level, keywords in degree_levels.items():
        if any(kw in text_lower for kw in keywords):
            found_degree = level
            break
    
    # Check for top institutions (simple check)
    top_institutions = ["iit", "nit", "bits", "mit", "stanford", "harvard", "iim"]
    top_school = any(inst in text_lower for inst in top_institutions)
    
    return {
        "degree_level": found_degree,
        "top_school": top_school,
        "gpa_mentioned": bool(re.search(r'gpa|cgpa|grade', text_lower))
    }


def calculate_experience_match(resume_text: str, experience_level: str) -> float:
    """Calculate how well the experience matches the required level."""
    years = extract_experience_years(resume_text)
    text_lower = resume_text.lower()
    
    # Keywords that signal level
    level_signals = {
        "internship": ["intern", "fresher", "final year", "student", "coursework"],
        "entry": ["fresher", "1 year", "2 years", "junior", "associate", "entry level"],
        "mid": ["3 years", "4 years", "5 years", "senior associate", "mid level"],
        "senior": ["6 years", "7 years", "8 years", "10 years", "senior", "lead", "principal"],
    }
    
    target_signals = level_signals.get(experience_level, [])
    signal_matches = sum(1 for s in target_signals if s in text_lower)
    
    # Year-based scoring
    year_ranges = {
        "internship": (0, 1),
        "entry": (0, 3),
        "mid": (3, 7),
        "senior": (6, 20),
    }
    
    min_years, max_years = year_ranges.get(experience_level, (0, 5))
    
    if years == 0:
        year_score = 50.0  # Can't determine, give partial credit
    elif min_years <= years <= max_years:
        year_score = 85.0
    elif years < min_years:
        year_score = max(30.0, 85.0 - (min_years - years) * 15)
    else:
        year_score = max(50.0, 85.0 - (years - max_years) * 5)
    
    signal_bonus = min(15.0, signal_matches * 5)
    
    return min(100.0, year_score + signal_bonus)


def calculate_education_match(resume_text: str, job_required_education: List[str]) -> float:
    """Calculate education match score."""
    text_lower = resume_text.lower()
    edu_info = extract_education_info(resume_text)
    
    # Check if any required education field is mentioned
    field_matches = sum(1 for edu in job_required_education if edu.lower() in text_lower)
    field_score = min(100.0, field_matches * 20)
    
    # Degree level bonus
    degree_bonus = 0
    if edu_info["degree_level"] in ["master", "phd"]:
        degree_bonus = 15
    elif edu_info["degree_level"] == "bachelor":
        degree_bonus = 10
    
    # Top school bonus
    school_bonus = 10 if edu_info["top_school"] else 0
    
    return min(100.0, field_score + degree_bonus + school_bonus)


def calculate_keyword_coverage(resume_text: str, all_keywords: List[str]) -> Tuple[float, List[str], List[str]]:
    """Calculate keyword coverage and return matched/missing lists."""
    text_lower = resume_text.lower()
    matched = []
    missing = []
    
    for keyword in all_keywords:
        pattern = r'\b' + re.escape(keyword.lower()) + r'\b'
        if re.search(pattern, text_lower):
            matched.append(keyword)
        else:
            missing.append(keyword)
    
    coverage = (len(matched) / max(len(all_keywords), 1)) * 100
    return coverage, matched, missing

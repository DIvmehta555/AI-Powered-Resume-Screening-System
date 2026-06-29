import fitz  # PyMuPDF
import docx
import re
import os


def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF file."""
    text = ""
    try:
        doc = fitz.open(file_path)
        for page in doc:
            text += page.get_text("text") + "\n"
        doc.close()
    except Exception as e:
        raise ValueError(f"Failed to parse PDF: {str(e)}")
    return text.strip()


def extract_text_from_docx(file_path: str) -> str:
    """Extract text from a DOCX file."""
    try:
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        raise ValueError(f"Failed to parse DOCX: {str(e)}")
    return text.strip()


def parse_resume(file_path: str) -> dict:
    """
    Parse a resume file (PDF or DOCX) and return structured text data.
    """
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == ".pdf":
        raw_text = extract_text_from_pdf(file_path)
    elif ext in [".docx", ".doc"]:
        raw_text = extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")
    
    # Basic structure analysis
    lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
    word_count = len(raw_text.split())
    
    # Detect sections
    sections = detect_sections(raw_text)
    
    return {
        "raw_text": raw_text,
        "lines": lines,
        "word_count": word_count,
        "sections": sections,
        "char_count": len(raw_text)
    }


def detect_sections(text: str) -> list:
    """Detect which sections are present in the resume."""
    text_lower = text.lower()
    section_keywords = {
        "Education": ["education", "academic", "degree", "university", "college", "school", "b.tech", "b.e."],
        "Experience": ["experience", "work history", "employment", "professional experience", "work experience"],
        "Skills": ["skills", "technical skills", "core competencies", "technologies", "tools"],
        "Projects": ["projects", "personal projects", "academic projects", "portfolio"],
        "Certifications": ["certifications", "certificates", "certified", "credential"],
        "Summary": ["summary", "objective", "profile", "about me", "career objective"],
        "Achievements": ["achievements", "accomplishments", "awards", "honors", "recognition"],
        "Languages": ["languages", "programming languages"],
        "Contact": ["email", "phone", "linkedin", "github", "contact"],
        "Publications": ["publications", "research", "papers", "articles"],
        "Volunteer": ["volunteer", "volunteering", "community service"],
        "Hobbies": ["hobbies", "interests", "activities", "extracurricular"]
    }
    
    found_sections = []
    for section, keywords in section_keywords.items():
        if any(kw in text_lower for kw in keywords):
            found_sections.append(section)
    
    return found_sections


def get_missing_sections(found_sections: list, experience_level: str) -> list:
    """Determine which important sections are missing."""
    essential = ["Education", "Skills", "Experience", "Contact"]
    important = ["Projects", "Summary"]
    
    if experience_level in ["mid", "senior"]:
        important.append("Achievements")
        important.append("Certifications")
    
    missing = []
    for section in essential + important:
        if section not in found_sections:
            missing.append(section)
    
    return missing


def analyze_formatting(resume_data: dict) -> float:
    """Score the formatting quality of the resume."""
    score = 100.0
    word_count = resume_data["word_count"]
    
    # Check resume length (ideal: 400-800 words for 1-2 pages)
    if word_count < 200:
        score -= 30
    elif word_count < 300:
        score -= 15
    elif word_count > 1200:
        score -= 20
    elif word_count > 1000:
        score -= 10
    
    # Check for key structural elements
    raw_text = resume_data["raw_text"]
    
    # Email present
    if not re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', raw_text):
        score -= 10
    
    # Phone number present
    if not re.search(r'(\+?\d[\d\s\-\(\)]{7,}\d)', raw_text):
        score -= 5
    
    # Check section count
    if len(resume_data["sections"]) < 3:
        score -= 20
    elif len(resume_data["sections"]) < 5:
        score -= 10
    
    return max(0, min(100, score))


def get_resume_length_feedback(word_count: int) -> str:
    """Return feedback on resume length."""
    if word_count < 200:
        return "Too Short"
    elif word_count < 300:
        return "A bit short"
    elif word_count <= 800:
        return "Perfect"
    elif word_count <= 1000:
        return "Slightly long"
    else:
        return "Too Long"

import sys
# Use ASCII only
def ok(msg): print("[OK] " + msg)
def err(msg): print("[ERR] " + msg)

try:
    import fastapi
    ok("FastAPI " + fastapi.__version__)
    import fitz
    ok("PyMuPDF " + fitz.version[0])
    import docx
    ok("python-docx OK")
    import uvicorn
    ok("uvicorn " + uvicorn.__version__)
    from app.services.resume_parser import parse_resume
    ok("resume_parser module OK")
    from app.services.nlp_processor import extract_skills, TECH_SKILLS
    ok("nlp_processor OK - " + str(len(TECH_SKILLS)) + " skills in database")
    from app.services.ats_scorer import calculate_ats_score
    ok("ats_scorer module OK")
    from app.services.jd_parser import get_job_description
    ok("jd_parser module OK")
    jd = get_job_description("software engineer", "entry")
    ok("JD database loaded: " + str(len(jd.get('required_skills', []))) + " required skills for SW Eng entry")
    print("")
    print("=== All checks passed! Backend is ready. ===")
except Exception as e:
    err("Error: " + str(e))
    import traceback
    traceback.print_exc()

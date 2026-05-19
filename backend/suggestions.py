from backend.data import SECTION_TERMS
from backend.score_helper import analyze_match
from backend.text_helper import contains_any, has_achievement, make_text_simple


def generate_suggestions_and_match_percent(resume_text, jd_text):
    analysis = analyze_match(resume_text, jd_text)
    suggestions = []
    resume_lower = make_text_simple(resume_text)

    # add skills which are in JD but not in resume
    for skill in analysis["missing_skills"][:8]:
        suggestions.append(f"Add '{skill}' as mentioned in job description")

    resume_roles = set(analysis["resume_roles"])
    jd_roles = set(analysis["jd_roles"])
    if analysis["jd_roles"] and not resume_roles & jd_roles:
        role_text = ", ".join(analysis["jd_roles"])
        suggestions.append(f"Align your summary/title with the target role: {role_text}")

    # basic resume sections
    if not contains_any(resume_lower, SECTION_TERMS["projects"]):
        suggestions.append("Include project experience")

    if not contains_any(resume_lower, SECTION_TERMS["experience"]):
        suggestions.append("Add work experience section")

    if not contains_any(resume_lower, SECTION_TERMS["skills"]):
        suggestions.append("Clearly mention your skills section")

    if not contains_any(resume_lower, SECTION_TERMS["education"]):
        suggestions.append("Add education details")

    if not has_achievement(resume_text):
        suggestions.append("Add measurable achievements with numbers, impact, or scale")

    if not suggestions:
        suggestions.append("Resume is well aligned with the job description. Add stronger metrics if possible.")

    updated_resume = "\n".join(suggestions)
    return updated_resume, analysis["match_percent"]

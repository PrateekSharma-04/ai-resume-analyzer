from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from backend.data import LOW_VALUE_SUGGESTIONS, NON_TECH_TERMS, SECTION_TERMS, TECH_TERMS
from backend.skill_helper import get_roles_from_text, get_skills_from_text
from backend.text_helper import contains_any, has_achievement, make_text_simple


def section_score(text):
    clean_text = make_text_simple(text)
    total_sections = len(SECTION_TERMS)
    found_sections = 0

    for section_name in SECTION_TERMS:
        section_words = SECTION_TERMS[section_name]
        if contains_any(clean_text, section_words):
            found_sections = found_sections + 1

    return (found_sections / total_sections) * 100


def achievement_score(text):
    if has_achievement(text):
        return 100
    return 45


def skill_overlap_score(resume_text, jd_text):
    resume_skills = get_skills_from_text(resume_text)
    jd_skills = get_skills_from_text(jd_text)

    if not jd_skills:
        return 0

    matched_skills = resume_skills & jd_skills
    score = (len(matched_skills) / len(jd_skills)) * 100
    return score


def role_match_score(resume_text, jd_text):
    resume_roles = get_roles_from_text(resume_text)
    jd_roles = get_roles_from_text(jd_text)

    # if JD has no clear role then give average marks
    if not jd_roles:
        return 60

    if resume_roles & jd_roles:
        return 100

    # if role is different but skills are matching then give partial marks
    resume_skills = get_skills_from_text(resume_text)
    jd_skills = get_skills_from_text(jd_text)
    if resume_skills & jd_skills:
        return 45

    return 0


def domain_match_score(resume_text, jd_text):
    resume_skills = get_skills_from_text(resume_text)
    resume_roles = get_roles_from_text(resume_text)
    jd_skills = get_skills_from_text(jd_text)
    jd_roles = get_roles_from_text(jd_text)

    resume_terms = resume_skills | resume_roles
    jd_terms = jd_skills | jd_roles

    resume_is_tech = bool(resume_terms & TECH_TERMS)
    jd_is_tech = bool(jd_terms & TECH_TERMS)
    resume_is_non_tech = bool(resume_terms & NON_TECH_TERMS)
    jd_is_non_tech = bool(jd_terms & NON_TECH_TERMS)

    # example: graphic designer resume for backend developer JD
    if (resume_is_non_tech and jd_is_tech) or (resume_is_tech and jd_is_non_tech):
        return 25

    if resume_terms and jd_terms:
        return 100

    return 60


def text_similarity_score(resume_text, jd_text):
    clean_resume = make_text_simple(resume_text)
    clean_jd = make_text_simple(jd_text)

    if not clean_resume or not clean_jd:
        return 0

    # TF-IDF checks how similar the complete text is
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True)
    vectors = vectorizer.fit_transform([clean_resume, clean_jd])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    return similarity * 100


def analyze_match(resume_text, jd_text):
    # get all useful things from resume and job description
    resume_skills = get_skills_from_text(resume_text)
    jd_skills = get_skills_from_text(jd_text)
    resume_roles = get_roles_from_text(resume_text)
    jd_roles = get_roles_from_text(jd_text)

    # calculate different scores
    skill_score = skill_overlap_score(resume_text, jd_text)
    role_score = role_match_score(resume_text, jd_text)
    text_score = text_similarity_score(resume_text, jd_text)
    domain_score = domain_match_score(resume_text, jd_text)
    section_marks = section_score(resume_text)
    achievement_marks = achievement_score(resume_text)
    resume_quality_score = (0.7 * section_marks) + (0.3 * achievement_marks)

    # final match percentage
    match_percent = (
        0.50 * skill_score
        + 0.25 * role_score
        + 0.15 * text_score
        + 0.05 * domain_score
        + 0.05 * resume_quality_score
    )

    # some simple fixes so score looks more natural
    if skill_score == 100 and role_score >= 45:
        match_percent = max(match_percent, 80)
    elif skill_score >= 70 and role_score >= 70:
        match_percent = max(match_percent, 75)
    elif role_score == 100 and 25 <= skill_score < 50:
        match_percent = max(match_percent, 57)
    elif domain_score <= 25 and skill_score == 0:
        match_percent = min(max(match_percent, 15), 25)

    match_percent = float(round(max(0, min(100, match_percent)), 2))

    matched_skills = sorted(resume_skills & jd_skills)
    missing_skills = sorted((jd_skills - resume_skills) - LOW_VALUE_SUGGESTIONS)
    extra_skills = sorted(resume_skills - jd_skills)

    result = {
        "match_percent": match_percent,
        "skill_score": float(round(skill_score, 2)),
        "role_score": float(round(role_score, 2)),
        "text_score": float(round(text_score, 2)),
        "domain_score": float(round(domain_score, 2)),
        "resume_quality_score": float(round(resume_quality_score, 2)),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "resume_roles": sorted(resume_roles),
        "jd_roles": sorted(jd_roles),
    }
    return result


def compute_similarity(resume_text, jd_text):
    return analyze_match(resume_text, jd_text)["match_percent"]

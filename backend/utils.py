from backend.ats import compute_ats_score
from backend.file_reader import process_files, read_file
from backend.score_helper import (
    achievement_score as _achievement_score,
    analyze_match,
    compute_similarity,
    domain_match_score as _domain_match_score,
    role_match_score as _role_match_score,
    section_score as _section_score,
    skill_overlap_score as _skill_overlap_score,
    text_similarity_score as _text_similarity_score,
)
from backend.skill_helper import get_roles_from_text, get_skills_from_text
from backend.suggestions import generate_suggestions_and_match_percent
from backend.text_helper import contains_any as _contains_any
from backend.text_helper import has_achievement, make_text_simple


# This file is kept small on purpose.
# The Streamlit app already imports from backend.utils,
# so we import all main functions here from smaller files.


def _normalize_text(text):
    return make_text_simple(text)


def _extract_skills(text):
    return get_skills_from_text(text)


def _extract_roles(text):
    return get_roles_from_text(text)

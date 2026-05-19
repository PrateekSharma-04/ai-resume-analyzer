import re

from backend.data import ROLE_ALIASES, SKILL_ALIASES
from backend.text_helper import make_text_simple


def get_skills_from_text(text):
    clean_text = make_text_simple(text)
    skills_found = set()

    for main_skill in SKILL_ALIASES:
        pattern = r"(?<![a-z0-9])" + re.escape(main_skill) + r"(?![a-z0-9])"
        if re.search(pattern, clean_text):
            skills_found.add(main_skill)

    return skills_found


def get_roles_from_text(text):
    clean_text = make_text_simple(text)
    roles_found = set()

    for main_role in ROLE_ALIASES:
        pattern = r"(?<![a-z0-9])" + re.escape(main_role) + r"(?![a-z0-9])"
        if re.search(pattern, clean_text):
            roles_found.add(main_role)

    return roles_found

import re

from backend.data import ACHIEVEMENT_WORDS, ROLE_ALIASES, SKILL_ALIASES


def has_achievement(text):
    small_text = text.lower()

    for word in ACHIEVEMENT_WORDS:
        if word in small_text:
            return True

    if re.search(r"\d+%", small_text):
        return True

    if re.search(r"\d+\+", small_text):
        return True

    if re.search(r"\d+\s*(years?|months?)", small_text):
        return True

    return False


def make_text_simple(text):
    # convert all text in same format so matching becomes easy
    text = text.lower()
    text = re.sub(r"c\+\+", "cpp", text)
    text = re.sub(r"c#", "csharp", text)
    text = re.sub(r"[^a-z0-9+#./]+", " ", text)

    # replace different names of same skill with one common name
    for main_skill in SKILL_ALIASES:
        all_names = SKILL_ALIASES[main_skill]
        for name in all_names:
            pattern = r"(?<![a-z0-9])" + re.escape(name.lower()) + r"(?![a-z0-9])"
            text = re.sub(pattern, main_skill, text)

    # same thing for job roles
    for main_role in ROLE_ALIASES:
        all_names = ROLE_ALIASES[main_role]
        for name in all_names:
            pattern = r"(?<![a-z0-9])" + re.escape(name.lower()) + r"(?![a-z0-9])"
            text = re.sub(pattern, main_role, text)

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def contains_any(text, words):
    for word in words:
        if word in text:
            return True
    return False

from backend.score_helper import achievement_score, section_score
from backend.text_helper import make_text_simple


def compute_ats_score(before_text, after_text):
    def score(text):
        clean_text = make_text_simple(text)
        words = clean_text.split()
        unique_words = len(set(words))

        length_score = min(100, (len(words) / 450) * 100)
        vocabulary_score = min(100, (unique_words / 180) * 100)
        resume_section_score = section_score(text)
        resume_achievement_score = achievement_score(text)

        final_score = (
            0.30 * length_score
            + 0.25 * vocabulary_score
            + 0.30 * resume_section_score
            + 0.15 * resume_achievement_score
        )
        return round(final_score, 2)

    return score(before_text), score(after_text)

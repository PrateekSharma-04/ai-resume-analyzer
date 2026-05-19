import streamlit as st

from backend.utils import (
    analyze_match,
    compute_ats_score,
    generate_suggestions_and_match_percent,
    process_files,
)


def show_score_message(match_percent):
    progress_value = int(match_percent)
    st.progress(progress_value)

    if match_percent >= 80:
        st.success(f"Excellent Match ({match_percent}%)")
    elif match_percent >= 60:
        st.warning(f"Moderate Match ({match_percent}%)")
    else:
        st.error(f"Low Match ({match_percent}%)")


def show_match_breakdown(analysis):
    st.markdown("### Match Breakdown")

    b1, b2, b3, b4 = st.columns(4)
    b1.metric("Skill Fit", f"{analysis['skill_score']}%")
    b2.metric("Role Fit", f"{analysis['role_score']}%")
    b3.metric("Text Similarity", f"{analysis['text_score']}%")
    b4.metric("Resume Quality", f"{analysis['resume_quality_score']}%")

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Matched Skills")
        if analysis["matched_skills"]:
            st.success(", ".join(analysis["matched_skills"]))
        else:
            st.warning("No direct skill matches found.")

    with c2:
        st.markdown("#### Missing Skills")
        if analysis["missing_skills"]:
            st.error(", ".join(analysis["missing_skills"]))
        else:
            st.success("No major required skills missing.")


def show_suggestions(updated_resume):
    st.markdown("### Improvement Suggestions")

    suggestions = []
    for line in updated_resume.splitlines():
        line = line.strip()
        if line:
            suggestions.append(line)

    for suggestion in suggestions:
        st.markdown(f"- {suggestion}")


def show_analysis_dashboard(resume_file, jd_file, include_ats):
    with st.spinner("Analyzing..."):
        # Process files
        resume_text, jd_text = process_files(resume_file, jd_file)

        # Get results
        updated_resume, match_percent = generate_suggestions_and_match_percent(resume_text, jd_text)
        analysis = analyze_match(resume_text, jd_text)

        st.markdown("## Analysis Dashboard")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Match Score", f"{match_percent}%")

        with col2:
            if include_ats:
                ats_score, _ = compute_ats_score(resume_text, resume_text)
                st.metric("ATS Score", f"{ats_score}")

        st.markdown("---")

        st.markdown("### Overall Match")
        show_score_message(match_percent)

        st.markdown("---")

        show_match_breakdown(analysis)

        st.markdown("---")

        show_suggestions(updated_resume)

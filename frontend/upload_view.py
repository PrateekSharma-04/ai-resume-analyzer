import streamlit as st


def show_upload_section():
    st.markdown("## Upload Documents")

    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown("### Resume")
        resume_file = st.file_uploader("Upload Resume", type=["pdf", "docx"])

    with col2:
        st.markdown("### Job Description")
        jd_file = st.file_uploader("Upload Job Description", type=["pdf", "docx"])

    st.markdown("---")

    include_ats = st.checkbox("Include ATS Score")

    st.markdown("")

    analyze_btn = st.button(
        "Analyze Resume",
        use_container_width=True,
        disabled=not (resume_file and jd_file),
    )

    return resume_file, jd_file, include_ats, analyze_btn

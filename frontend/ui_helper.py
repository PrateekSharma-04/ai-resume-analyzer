import streamlit as st


def load_css():
    with open("frontend/styles/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def show_header():
    st.markdown('<div class="title">AI Resume Analyzer</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Smart Resume Screening using ML</div>', unsafe_allow_html=True)

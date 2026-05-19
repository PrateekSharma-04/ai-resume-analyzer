import os
import sys

import streamlit as st

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from frontend.dashboard_view import show_analysis_dashboard
from frontend.ui_helper import load_css, show_header
from frontend.upload_view import show_upload_section


st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

load_css()
show_header()

resume_file, jd_file, include_ats, analyze_btn = show_upload_section()

if analyze_btn and resume_file and jd_file:
    show_analysis_dashboard(resume_file, jd_file, include_ats)

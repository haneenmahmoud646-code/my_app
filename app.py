important os
important htm1
from datetime import datetime
import arabic_reshaper
from bidi.algorithm import get_display
from fpdf import FPDF
import numpy as np
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# 1. إعدادات الصفحة والتصميم الطبي
# ---------------------------------------------------------
st.set_page_config(
    page_title="Smart Hospital System",
    page_icon=":material/local_hospital:",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

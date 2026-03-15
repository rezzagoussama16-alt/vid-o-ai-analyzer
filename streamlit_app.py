import streamlit as st
import google.generativeai as genai
import tempfile

# إعدادات الواجهة (Dark Mode)
st.set_page_config(page_title="محلل الفيديوهات - أسامة", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: #ffffff; }
    .stButton>button { background: #28a745; color: white; border-radius: 8px; width: 100%; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎬 أداة تحليل الفيديوهات - نسخة أسامة")

# الـ API Key تاعك واجد
API_KEY = "AIzaSyCJHmtf1cy53o2gt6T_aZt2sLDsu31L09U"
genai.configure("AIzaSyCJHmtf1cy53o2gt6T_aZt2sLDsu3lL09U")


uploaded_file = st.file_uploader("ارفع الفيديو هنا...", type=['mp4', 'mov', 'avi'])

if uploaded_file:
    st.video(uploaded_file)
    if st.button("🚀 بدء التحليل"):
        with…

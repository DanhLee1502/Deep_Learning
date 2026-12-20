# streamlit_app.py
import spacy
import spacy_streamlit
import streamlit as st

# [Sửa] spacy_streamlit còn gọi tên hàm cũ đã bị Streamlit gỡ
if not hasattr(st, 'experimental_rerun'):
    st.experimental_rerun = st.rerun

# small = spacy.load('en_core_web_sm')
# medium = spacy.load('en_core_web_md')
# models = [small, medium]
models = ["en_core_web_sm", "en_core_web_md"]
default_text = "Sundar Pichai is the CEO of Google."
spacy_streamlit.visualize(models, default_text)
# Chạy trong terminal: streamlit run streamlit_app.py

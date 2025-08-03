import streamlit as st
from text_summarizer import summarize_text
import tempfile

st.set_page_config(page_title="AI Text Summarizer", layout="centered")

st.title("🧠 AI Text & PDF Summarizer")
st.markdown("Summarize any long text or PDF using OpenAI GPT-4o")

# Input type
input_type = st.radio("Select Input Type:", ("Text", "PDF"))

# Input area
input_data = None

if input_type == "Text":
    input_data = st.text_area("Paste your text below:", height=250)
else:
    uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if uploaded_file:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            input_data = tmp_file.name

# Summary length
max_points = st.slider("Number of bullet points", min_value=2, max_value=10, value=3)

# Submit button
if st.button("Summarize"):
    if not input_data:
        st.warning("Please provide text or upload a PDF.")
    else:
        with st.spinner("Summarizing..."):
            summary = summarize_text(input_data, is_pdf=(input_type == "PDF"), max_points=max_points)
            st.success("Done!")
            st.markdown("### 📋 Summary:")
            st.markdown(summary)
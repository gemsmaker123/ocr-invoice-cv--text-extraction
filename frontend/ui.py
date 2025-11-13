import streamlit as st
import requests

def run_streamlit_ui():
    st.set_page_config(page_title="CV & Invoice Extractor", layout="centered")
    st.title("CV & Invoice Extractor")

    file_type = st.radio("Choose file type:", ["cv", "invoice"])
    uploaded_file = st.file_uploader("Upload file", type=["pdf", "png", "jpg", "jpeg"])

    if uploaded_file and st.button("Extract"):
        with st.spinner("Processing..."):
            files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
            response = requests.post(f"http://localhost:8000/extract/{file_type}", files=files)
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    st.success("Extraction Successful")
                    st.json(data["result"])
                else:
                    st.error(data.get("details", "Error"))
            else:
                st.error("Server error")

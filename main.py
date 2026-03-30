import streamlit as st
import PyPDF2 as pypdf
import google.generativeai as genai
import os

st.set_page_config(page_title="PDF Text Extractor", page_icon="📄")

st.title("📄 PDF Text Extractor")

with st.container():
    st.header("Upload PDF Files")
    kriteria_lowongan = st.text_input("Masukkan kriteria lowongan kerja (misalnya: 'Data Scientist')", "")
    uploaded_file = st.file_uploader("Unggah file PDF", accept_multiple_files=True, type=["pdf"])

    if st.button("Proses PDF"):
        if uploaded_file:
            with st.spinner("Sedang menyeleksi CV..."):
                
                genai.configure(api_key="MASUKKAN_API_KEY_ANDA_DISINI")
                model = genai.GenerativeModel("gemini-2.5-flash")

                st.subheader("Hasil Analisis per Kandidat:")

                for file in uploaded_file:
                    
                    teks_cv_satuan = "" 
                    
                    pdf_reader = pypdf.PdfReader(file)
                    for page in pdf_reader.pages:
                        teks_cv_satuan += page.extract_text()

                    instruction = f"""Lu adalah HRD Profesional. 
                    Bandingkan isi CV ini: {teks_cv_satuan} dengan syarat lowongan ini: {kriteria_lowongan}. 
                    Kasih skor 0-100% dan 1 kalimat alasan."""
                    
                    response = model.generate_content(instruction)
                    
                    with st.expander(f"Hasil untuk: {file.name}"):
                        st.info(response.text)
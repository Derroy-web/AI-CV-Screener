# 📄 Smart ATS: AI CV Screener 🤖💼

## 📌 Deskripsi Proyek
Smart ATS (Applicant Tracking System) adalah aplikasi web berbasis Artificial Intelligence yang dirancang untuk membantu tim HRD / Perekrut melakukan *screening* ratusan CV secara otomatis, objektif, dan instan.

Dibandingkan dengan sistem ATS tradisional yang hanya mengandalkan *keyword matching* (pencarian kata kunci kaku), aplikasi ini menggunakan **Google Gemini 2.5 Flash** untuk memahami makna semantik dari CV dan mencocokkannya dengan kriteria lowongan secara cerdas (semantic matching).

---

## ✨ Fitur Utama (The Magic)
- **🚀 Bulk PDF Processing:** Mendukung unggahan banyak file CV (PDF) sekaligus.
- **🧠 AI Semantic Scoring:** AI membaca, memahami, dan memberikan skor kecocokan (0-100%) berdasarkan kriteria lowongan yang diketik oleh HRD.
- **💬 Transparent Reasoning:** Tidak hanya memberikan angka, AI memberikan 1 kalimat alasan logis mengapa kandidat tersebut mendapatkan skor tersebut (Anti-Blackbox AI).
- **🖥️ Interactive Web UI:** Antarmuka pengguna yang bersih dan responsif menggunakan Streamlit.

---

## 🛠️ Tech Stack (Teknologi yang Digunakan)
- **Frontend / UI:** `Streamlit`
- **PDF Extraction:** `PyPDF2`
- **LLM / AI Engine:** `google-generativeai` (Gemini 2.5 Flash)
- **Language:** Python 3.9+

---

## 🚀 Cara Menjalankan Aplikasi (Local Setup)

1. **Clone repository ini:**
   ```bash
   git clone [https://github.com/username-lu/cv-screener-ai.git](https://github.com/username-lu/cv-screener-ai.git)
   cd cv-screener-ai

2. **Install semua dependensi (Library):**
   ```bash
   pip install streamlit PyPDF2 google-generativeai

3. **Siapkan API Key:**
   Pastikan Anda memiliki API Key dari Google AI Studio. Masukkan API Key Anda pada bagian genai.configure(api_key="API_KEY_ANDA") di dalam source code.

4. **Jalankan Aplikasi Streamlit:**
   Gunakan perintah berikut:

   ```bash
   streamlit run nama_file_anda.py
   
5. **Buka browser di http://localhost:8501**

## Contoh Output

![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)

## ⚠️ Catatan Penting
Keamanan Data: Aplikasi ini memproses data sensitif (CV). Jangan mempublikasikan API Key Anda di GitHub public. Gunakan .env atau Streamlit Secrets untuk mode production.
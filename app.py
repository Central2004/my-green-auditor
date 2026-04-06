import streamlit as st
from google import genai
import json
from fpdf import FPDF
import datetime

# --- 1. SETUP & AUTH ---
# 2026 UPDATE: Ensure you have your key from AI Studio
API_KEY = "AIzaSyDd--19fQVTZyOSWFmMGmcX1bLt7Lb49Ys"
client = genai.Client(api_key=API_KEY)

st.set_page_config(page_title="EcoLogic AI Pro", page_icon="🌿", layout="wide")

# --- 2. THE PDF ENGINE (Simplified for no errors) ---
def create_pdf(data):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("helvetica", "B", 20)
    pdf.set_text_color(30, 80, 30)
    pdf.cell(0, 20, "EcoLogic Pro Sustainability Audit", ln=True, align='C')
    
    pdf.set_font("helvetica", "B", 14)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 10, f"Efficiency Grade: {data.get('grade', 'N/A')}", ln=True)
    
    pdf.set_font("helvetica", "", 12)
    pdf.multi_cell(0, 10, f"Summary: {data.get('summary', 'No summary available.')}")
    
    pdf.ln(5)
    pdf.set_font("helvetica", "B", 12)
    pdf.cell(0, 10, "Optimization Tips:", ln=True)
    
    for item in data.get('findings', []):
        pdf.set_font("helvetica", "B", 10)
        pdf.cell(0, 8, f"- {item.get('issue', 'Point')}", ln=True)
        pdf.set_font("helvetica", "", 10)
        pdf.multi_cell(0, 6, f"Fix: {item.get('fix', 'N/A')}")
        
    # Return as bytes for Streamlit download
    return pdf.output()

# --- 3. THE UI ---
st.title("🌿 EcoLogic AI: Enterprise Green Auditor")
st.write("Professional Code Sustainability Suite (2026 Edition)")

col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.subheader("Source Code")
    lang = st.selectbox("Language", ["Python", "JavaScript", "C++", "Java"])
    code = st.text_area("Paste code to audit:", height=300)
    run_btn = st.button("🚀 GENERATE PROFESSIONAL AUDIT")

with col2:
    st.subheader("Audit Results")
    if run_btn and code:
        with st.spinner("Analyzing Carbon Impact..."):
            try:
                # The Pro Prompt
                prompt = (
                    f"Perform a green audit on this {lang} code. "
                    "Return ONLY JSON with these keys: "
                    "'grade', 'summary', 'findings' (list of 'issue' and 'fix'), "
                    "'optimized_code'. CODE: " + code
                )
                
                # Using the 2026 Stable Model
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=prompt
                )
                
                # Parse logic
                raw_text = response.text.strip()
                if "```json" in raw_text:
                    raw_text = raw_text.split("```json")[1].split("```")[0].strip()
                
                res = json.loads(raw_text)
                
                # Display results
                st.success(f"### Grade: {res['grade']}")
                st.info(res['summary'])
                
                with st.expander("✨ View Optimized Code"):
                    st.code(res.get('optimized_code'), language=lang.lower())
                
                # PDF Download
                pdf_bytes = create_pdf(res)
                st.download_button(
                    label="📥 Download PDF Certificate",
                    data=bytes(pdf_bytes),
                    file_name="EcoLogic_Audit.pdf",
                    mime="application/pdf"
                )
                
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.write("Results will appear here.")
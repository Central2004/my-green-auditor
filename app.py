import streamlit as st
from google import genai
import json
from fpdf import FPDF
import datetime

# 1. PAGE SETUP
st.set_page_config(page_title="EcoLogic AI Pro", page_icon="🌿", layout="wide")

# 2. MAIN HEADER
st.title("🌿 EcoLogic AI: Enterprise Green Auditor")
st.markdown("### Professional Code Sustainability Suite (2026 Edition)")

st.divider()

# 3. AUTHENTICATION (THIS IS WHAT WAS MISSING)
# Putting it in a 'warning' box makes it impossible to miss!
st.subheader("🔑 STEP 1: AUTHENTICATION")
auth_col1, auth_col2 = st.columns([2, 1])

with auth_col1:
    api_key = st.text_input("Enter Gemini API Key to unlock:", type="password", help="Get your key at aistudio.google.com")

with auth_col2:
    st.info("💡 Need a key? [Get one for free here](https://aistudio.google.com/)")

# STOP THE APP HERE IF NO KEY
if not api_key:
    st.warning("⚠️ Please enter your API Key above to see the Audit Tools.")
    st.stop()

# 4. INITIALIZE CLIENT
try:
    client = genai.Client(api_key=api_key)
except Exception:
    st.error("Invalid API Key format. Please re-enter.")
    st.stop()

st.success("✅ Authentication Successful! Audit Tools Unlocked.")
st.divider()

# 5. THE AUDIT TOOLS (Only shows after key is entered)
col1, col2 = st.columns(2)

with col1:
    st.subheader("💻 Source Code")
    lang = st.selectbox("Programming Language", ["Python", "JavaScript", "C++", "Java", "Go"])
    user_code = st.text_area("Paste code to audit carbon footprint:", height=300, placeholder="def example_function():\n    pass")
    run_btn = st.button("🚀 RUN GREEN AUDIT")

with col2:
    st.subheader("📊 Audit Results")
    if run_btn and user_code:
        with st.spinner("AI is calculating Carbon Impact..."):
            try:
                # Optimized prompt
                prompt = (
                    f"Audit this {lang} code for energy efficiency. "
                    "Return ONLY JSON with keys: 'grade', 'summary', 'optimized_code'. "
                    f"CODE: {user_code}"
                )
                
                response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
                
                # Cleanup JSON
                raw = response.text.strip()
                if "```json" in raw:
                    raw = raw.split("```json")[1].split("```")[0].strip()
                
                res = json.loads(raw)
                
                # Display UI Results
                st.success(f"### Efficiency Grade: {res['grade']}")
                st.info(res['summary'])
                
                with st.expander("✨ View Carbon-Optimized Code"):
                    st.code(res.get('optimized_code'), language=lang.lower())
                
                # PDF Generator
                def create_pdf(data):
                    pdf = FPDF()
                    pdf.add_page()
                    pdf.set_font("helvetica", "B", 18)
                    pdf.cell(0, 15, "EcoLogic Sustainability Audit", ln=True, align='C')
                    pdf.set_font("helvetica", "B", 12)
                    pdf.cell(0, 10, f"Grade: {data.get('grade')}", ln=True)
                    pdf.set_font("helvetica", "", 12)
                    pdf.multi_cell(0, 10, f"Audit Summary:\n{data.get('summary')}")
                    pdf.set_font("helvetica", "I", 8)
                    pdf.cell(0, 10, f"Date: {datetime.datetime.now()}", ln=True)
                    return pdf.output()

                pdf_out = create_pdf(res)
                st.download_button("📥 Download PDF Report", data=bytes(pdf_out), file_name="Green_Audit.pdf")
                
            except Exception as e:
                st.error(f"Audit Error: {e}")
    else:
        st.write("Results will appear here after you click the button.")

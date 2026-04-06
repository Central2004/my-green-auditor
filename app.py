import streamlit as st
from google import genai
import json
from fpdf import FPDF
import datetime

# 1. PAGE SETUP
st.set_page_config(page_title="EcoLogic AI", page_icon="🌿", layout="wide")

# 2. HEADER
st.title("🌿 EcoLogic AI Sustainability Auditor")
st.markdown("### Professional Enterprise Edition")

# 3. THE KEY BOX (VISIBLE ON ALL DEVICES)
api_key = st.text_input("🔑 STEP 1: Enter your Gemini API Key", type="password")
st.caption("Get your free key at [aistudio.google.com](https://aistudio.google.com/)")

if not api_key:
    st.info("👋 Welcome! Please paste your API Key above to unlock the AI Auditor.")
    st.stop()

# 4. APP LOGIC
try:
    client = genai.Client(api_key=api_key)
except Exception as e:
    st.error("Invalid API Key.")
    st.stop()

st.divider()
col1, col2 = st.columns(2)

with col1:
    st.subheader("📁 Source Code")
    lang = st.selectbox("Select Language", ["Python", "JavaScript", "C++", "Java"])
    user_code = st.text_area("Paste code here:", height=300)
    run_btn = st.button("🚀 RUN GREEN AUDIT")

with col2:
    st.subheader("📊 Results")
    if run_btn and user_code:
        with st.spinner("Analyzing..."):
            try:
                prompt = f"Audit this {lang} code for energy efficiency. Return ONLY JSON with keys: 'grade', 'summary', 'optimized_code'. CODE: {user_code}"
                response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
                raw = response.text.strip()
                if "
http://googleusercontent.com/immersive_entry_chip/0

### Step 2: How to "Paste" it on GitHub:

1.  Open your GitHub repository named `my-green-auditor`.
2.  Click on the file named **`app.py`**.
3.  Click the **Pencil Icon** ✏️ (it's near the top right of the code area) to start editing.
4.  Click inside the code box, press **Ctrl + A** (to select everything), and hit **Delete**.
5.  **Paste** the code you just copied from me.
6.  Scroll to the bottom and click the **Green Button** that says **"Commit changes"**.

### Step 3: Check your Website:
Go to your `xxx.streamlit.app` link and refresh the page. You should now see the **"STEP 1: Enter your Gemini API Key"** box right at the top of the screen.

**Can you see the code block above to copy it?**

import streamlit as st
import json
import requests

# ---------------- CONFIG ----------------

API_KEY = "AIzaSyDQ2LXzgf2jXHGamsMR0wooBgrjRVgyN1I"

URL = (
    "https://generativelanguage.googleapis.com/v1beta/"
    f"models/gemini-flash-latest:generateContent?key={API_KEY}"
)

REGULATORY_CONTEXT = """
[OF-26] PRA Rulebook Own Funds Part Article 26:
Common Equity Tier 1 (CET1) items include paid-up capital, retained earnings,
and other reserves after regulatory deductions.

[COREP-C01-R010-C010]:
COREP template C 01.00 Row 010 Column 010 shall report total CET1 capital.

[COREP-C01-R020-C010]:
COREP template C 01.00 Row 020 Column 010 shall report Additional Tier 1 capital.

[COREP-C01-R030-C010]:
COREP template C 01.00 Row 030 Column 010 shall report Tier 2 capital.
"""

PROMPT = """
You are a PRA COREP reporting assistant.

Using ONLY the regulatory context provided, generate COREP reporting output.

Rules:
- Output MUST be valid JSON
- Follow the schema exactly
- Do NOT include markdown
- Do NOT include explanations
- Return JSON ONLY

Regulatory Context:
{context}

Reporting Scenario:
{scenario}
"""

# ---------------- HELPERS ----------------

def extract_json(text):
    text = text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
    return json.loads(text.strip())

def generate_corep_json(scenario):
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": PROMPT.format(
                            context=REGULATORY_CONTEXT,
                            scenario=scenario
                        )
                    }
                ]
            }
        ]
    }

    response = requests.post(URL, json=payload)
    response.raise_for_status()

    raw = response.json()["candidates"][0]["content"]["parts"][0]["text"]
    return extract_json(raw)

# ---------------- UI SETUP ----------------

st.set_page_config(
    page_title="PRA COREP Assistant",
    page_icon="🏦"
)

st.markdown("""
<style>

/* REMOVE ALL DEFAULT STREAMLIT SPACING */
section.main > div {
    padding-top: 0rem !important;
    padding-bottom: 0rem !important;
}

.block-container {
    padding-top: 1.2rem !important;
    padding-bottom: 0rem !important;
}

/* BACKGROUND */
.stApp {
    background: linear-gradient(180deg, #f8fafc, #eef2f7);
}

/* HEADERS */
h1 {
    color: #0f2a44;
    margin-bottom: 0px !important;
}

/* SUBTITLE */
.subtitle {
    color: #5f6c7b;
    font-size: 15px;
    margin-bottom: 14px;
}

/* CARD */
.card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.08);
    margin-bottom: 0px;
}

/* BUTTON */
.stButton > button {
    width: 100%;
    height: 48px;
    border-radius: 10px;
    font-size: 16px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- PAGE ----------------

st.markdown("<h1>🏦 PRA COREP Assistant</h1>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>LLM-assisted COREP C 01.00 structured output</div>",
    unsafe_allow_html=True
)

# Scenario card
st.markdown("<div class='card'>", unsafe_allow_html=True)
scenario = st.text_area(
    "📄 Reporting Scenario",
    height=140,
    placeholder="Example: The bank has CET1 capital of £120m, AT1 capital of £30m, and Tier 2 capital of £20m."
)
st.markdown("</div>", unsafe_allow_html=True)

# Button
clicked = st.button("🚀 Generate COREP JSON")

# Result card (ONLY when clicked)
if clicked:
    if not scenario.strip():
        st.error("Please enter a reporting scenario.")
    else:
        with st.spinner("Generating structured JSON..."):
            try:
                result = generate_corep_json(scenario)

                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.success("JSON generated successfully")
                st.json(result)
                st.markdown("</div>", unsafe_allow_html=True)

            except Exception as e:
                st.error("Failed to generate JSON")
                st.code(str(e))
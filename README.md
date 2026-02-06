# 🏦 PRA COREP Assistant

A Streamlit app that generates structured COREP C 01.00 regulatory reporting JSON using Google's Gemini AI.

## 🚀 Quick Start

1. **📦 Install dependencies:**
```bash
   pip install streamlit requests
```

2. **🔑 Add your Google Gemini API key** (replace `YOUR_API_KEY_HERE` in the code)

3. **▶️ Run:**
```bash
   streamlit run main.py
```

## 💡 Usage

📝 Enter a reporting scenario → 🎯 Click "Generate COREP JSON" → ✅ Get structured output

**Example Input:**
```
The bank has CET1 capital of £120m, AT1 capital of £30m, and Tier 2 capital of £20m
```

## ⚙️ What It Does

- 🔄 Converts natural language banking scenarios into COREP C 01.00 JSON format
- 📋 Uses PRA regulatory context (OF-26, COREP templates)
- 🎨 Provides clean UI for input/output

## 📋 Requirements

- 🐍 Python 3.7+
- 📚 Streamlit, Requests
- 🔐 Google Gemini API key

---

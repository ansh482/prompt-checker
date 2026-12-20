# Prompt Checker

A small Streamlit app that scores a prompt against 20 prompt-engineering standards and rewrites it for you, using Llama 3.3 70B on Groq.

## What it does
- Paste a prompt and get a score out of 20
- See a PASS/FAIL breakdown for each standard (clear role, output format, audience, tone, constraints and more)
- Read a short analysis of the biggest weaknesses
- Get an improved version of your prompt, ready to copy

## Tech
- Python and Streamlit
- Groq API (`llama-3.3-70b-versatile`)
- python-dotenv for configuration

## Run it locally
```bash
git clone https://github.com/ansh482/prompt-checker.git
cd prompt-checker
pip install -r requirements.txt
```

Create a `.env` file in the project folder. It is git-ignored: never commit it.
```
GROQ_API_KEY=your_key_here
```

Get a key from https://console.groq.com/keys, then start the app:
```bash
streamlit run app.py
```

## Project structure
- `app.py`: the Streamlit interface
- `checker.py`: the 20 standards, the Groq call and score parsing
- `requirements.txt`: dependencies

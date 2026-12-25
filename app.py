import logging
import streamlit as st
from groq import GroqError
from checker import check_prompt

st.set_page_config(page_title="Prompt Checker", page_icon="✅", layout="centered")
st.title("AI Prompt Quality Checker")
st.markdown("Paste your prompt below. We score it against **20 professional standards** and give you a better version instantly.")
st.markdown("---")

user_prompt = st.text_area(label="Your Prompt", placeholder="e.g. Write me a blog post about AI...", height=200)

if st.button("Check My Prompt", use_container_width=True):
    if not user_prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        try:
            with st.spinner("Groq is evaluating your prompt against 20 standards..."):
                result = check_prompt(user_prompt)
        except GroqError:
            logging.exception("Groq request failed")
            st.error("Groq couldn't check your prompt. Try again in a minute. If it keeps failing, the app's log has the reason.")
            st.stop()
        score_text = result["score"]
        if score_text is None:
            st.warning("Groq didn't return a score this time. Please try again.")
            st.stop()
        score_num = int(score_text.split("/")[0])
        st.markdown(f"## Score: `{score_text}`")
        if score_num >= 15:
            st.success("Strong prompt! Minor improvements only.")
        elif score_num >= 10:
            st.warning("Average prompt. Improvements needed.")
        else:
            st.error("Weak prompt. Major rewrite recommended.")
        st.progress(score_num / 20)
        st.markdown("---")
        raw = result["raw_response"]
        with st.expander("See Full 20-Standard Breakdown"):
            if "SCORES:" in raw:
                scores_section = raw.split("OVERALL_SCORE:")[0].replace("SCORES:", "").strip()
                st.text(scores_section)
        if "ANALYSIS:" in raw:
            analysis = raw.split("ANALYSIS:")[1].split("IMPROVED_PROMPT:")[0].strip()
            st.markdown("### Analysis")
            st.info(analysis)
        if "IMPROVED_PROMPT:" in raw:
            improved = raw.split("IMPROVED_PROMPT:")[1].strip()
            st.markdown("### Your Improved Prompt")
    
            st.code(improved, language="text")

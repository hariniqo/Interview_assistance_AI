import json
import os

import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant", page_icon="🎤", layout="wide")

client = Groq(api_key=os.environ.get("Interview_assistance_key") or st.secrets["Interview_assistance_key"])


def generate(role, level, count):
    prompt = (
        f"Create {count} interview questions for a {level} {role}. "
        'Return ONLY a JSON array of objects with keys "question" and "hint". No extra text.'
    )
    resp = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
    )
    text = resp.choices[0].message.content.strip()
    text = text.removeprefix("```json").removeprefix("```").removesuffix("```").strip()
    return json.loads(text)


# SIDEBAR: left panel for the inputs
with st.sidebar:
    st.title("AI Interview Assistant")
    st.write("Created by HARINI")

    # DROP-DOWN: pick one job role from a list
    role = st.selectbox("Job role",
                        ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"])

    # OPTION SELECTION: all choices visible, pick one
    level = st.radio("Experience level", ["Fresher", "1-3 years", "3+ years"])

    count = st.slider("Number of questions", 3, 10, 5)
    start = st.button("Start interview", type="primary")

# Generate questions when the button is clicked
if start:
    try:
        # LOADING ICON: spins while the code inside runs
        with st.spinner("Your interviewer is preparing..."):
            st.session_state["questions"] = generate(role, level, count)
            st.session_state["current"] = 0
    except Exception as e:
        st.error(f"Could not generate questions. Try again. Details: {e}")

# Show one question at a time
questions = st.session_state.get("questions")

if not questions:
    st.header("Ready when you are.")
    st.write("Choose a role and level in the sidebar, then click Start interview.")
else:
    i = st.session_state["current"]
    st.subheader(f"Question {i + 1} of {len(questions)}")
    st.write(questions[i]["question"])

    st.text_area("Your answer", key=f"answer_{i}", height=160)
    with st.expander("What a strong answer covers"):
        st.write(questions[i]["hint"])

    col1, col2 = st.columns(2)
    if col1.button("Previous", disabled=i == 0):
        st.session_state["current"] -= 1
        st.rerun()
    if col2.button("Next", disabled=i == len(questions) - 1):
        st.session_state["current"] += 1
        st.rerun()

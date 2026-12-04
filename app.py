import html
import json

import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant", layout="wide", initial_sidebar_state="expanded")

# Design: calm and professional. Navy text, one blue accent, white cards.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
.stApp { background:#F5F7FA; color:#172033; }
.stApp h1, .stApp p, .stApp label, .stApp button, .stApp textarea { font-family:'Inter', 'Segoe UI', sans-serif; }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1120px; padding-top:3.5rem; }
.stApp h1 { color:#172033; font-size:1.75rem; font-weight:700; letter-spacing:-.02em; line-height:1.2; padding:0 0 .3rem; }
.byline { color:#566074; font-size:.9rem; margin-bottom:.8rem; }
.byline b { color:#172033; font-weight:600; }
.st-key-setup { background:#fff; border:1px solid #DDE2EA; border-radius:12px; padding:1.25rem; }
.stage { background:#fff; border:1px solid #DDE2EA; border-top:3px solid #1D4ED8; border-radius:12px;
  padding:2rem; min-height:300px; display:flex; flex-direction:column; justify-content:space-between; gap:1.5rem; margin-bottom:.8rem; }
.stage .meta { display:flex; justify-content:space-between; flex-wrap:wrap; gap:.6rem; color:#566074; font-size:.875rem; }
.stage .meta .topic { color:#1D4ED8; font-weight:600; }
.stApp .stage .q { color:#172033; font-size:1.45rem; font-weight:600; line-height:1.45; margin:0; overflow-wrap:anywhere; }
.stApp .stage .big { color:#172033; font-size:2rem; font-weight:700; letter-spacing:-.02em; margin:auto 0 0; }
.stApp .stage .sub { color:#566074; font-size:1rem; margin:0 0 auto; max-width:48ch; }
.track { display:flex; gap:4px; }
.track i { flex:1; height:4px; border-radius:2px; background:#DDE2EA; }
.track i.done { background:#172033; }
.track i.now { background:#1D4ED8; }
.stApp textarea { background:#fff; color:#172033; }
.stApp button[kind="primary"], .stApp button[kind="secondary"] { border-radius:8px; min-height:2.75rem; font-weight:600; }
</style>
""", unsafe_allow_html=True)

if "Interview_assistance_key" not in st.secrets:
    st.error("API key missing. Add Interview_assistance_key to your Streamlit secrets.")
    st.stop()

client = Groq(api_key=st.secrets["Interview_assistance_key"])


def generate(role, level, count):
    prompt = (
        f"Generate {count} interview questions for a {level} candidate applying for the role of {role}. "
        'Reply only with JSON in this form: {"questions": [{"topic": "short topic", '
        '"question": "the question", "hint": "what a strong answer covers, in 2-3 sentences"}]}'
    )
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "You are a technical interviewer with 10 years of experience."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,
        response_format={"type": "json_object"},
    )
    items = json.loads(response.choices[0].message.content)["questions"]
    return [{k: str(q[k]) for k in ("topic", "question", "hint")} for q in items]


def save_answer(i, key):
    st.session_state["answers"][i] = st.session_state[key]


def move(step):
    st.session_state["current"] += step


with st.sidebar:
    st.subheader("Interview tips")
    st.markdown("- Explain your thinking step by step\n"
                "- Use examples from your own projects\n"
                "- Say so if you are unsure, then reason it out")

left, right = st.columns([1, 2], gap="large")

with left:
    st.title("AI Interview Assistant")
    st.markdown('<p class="byline">Created by <b>Harini</b></p>', unsafe_allow_html=True)
    with st.container(key="setup"):
        role = st.selectbox("Job role",
                            ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"])
        level = st.radio("Experience level", ["Fresher", "1-3 years", "3+ years"])
        count = st.slider("Number of questions", 3, 10, 5)
        clicked = st.button("Start interview", type="primary", width="stretch")

with right:
    if clicked:
        try:
            with st.spinner("Your interviewer is preparing..."):
                questions = generate(role, level, count)
            if not questions:
                raise ValueError("The model returned no questions.")
            st.session_state.update(
                questions=questions, answers={}, current=0, role=role, level=level,
                round=st.session_state.get("round", 0) + 1,
            )
        except Exception as e:
            st.error(f"Questions could not be generated. Select Start interview to try again. Details: {e}")

    questions = st.session_state.get("questions")
    if not questions:
        st.markdown(
            '<div class="stage"><p class="big">Prepare for your interview</p>'
            '<p class="sub">Choose a role and level, then select Start interview. '
            'You will get one question at a time.</p></div>', unsafe_allow_html=True)
    else:
        i, total = st.session_state["current"], len(questions)
        q, answers = questions[i], st.session_state["answers"]
        track = "".join(
            f'<i class="{"now" if n == i else "done" if answers.get(n, "").strip() else ""}"></i>'
            for n in range(total))
        st.markdown(
            f'<div class="stage"><div class="meta"><span class="topic">{html.escape(q["topic"])}</span>'
            f'<span>Question {i + 1} of {total}</span></div>'
            f'<p class="q">{html.escape(q["question"])}</p>'
            f'<div class="track">{track}</div></div>', unsafe_allow_html=True)

        key = f"answer_{st.session_state['round']}_{i}"
        st.text_area("Your answer", value=answers.get(i, ""), key=key, height=160,
                     placeholder="Answer as you would in the real interview",
                     on_change=save_answer, args=(i, key))
        with st.expander("What a strong answer covers", key=f"hint_{st.session_state['round']}_{i}"):
            st.write(q["hint"])

        back, forward = st.columns(2)
        back.button("Previous question", on_click=move, args=(-1,), disabled=i == 0, width="stretch")
        forward.button("Next question", on_click=move, args=(1,), disabled=i == total - 1,
                       type="primary", width="stretch")

        notes = "\n\n".join(
            f"Question {n + 1} ({x['topic']})\n{x['question']}\n\n"
            f"My answer:\n{answers.get(n, '')}\n\nStrong answer covers: {x['hint']}"
            for n, x in enumerate(questions))
        st.download_button("Download my interview", f"{st.session_state['role']} ({st.session_state['level']})\n\n{notes}",
                           "interview_practice.txt", width="stretch")

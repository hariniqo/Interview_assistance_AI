import html
import json

import streamlit as st
from groq import Groq

st.set_page_config(page_title="AI Interview Assistant", page_icon="🎤", layout="wide",
                   initial_sidebar_state="expanded")

# Design: an interview "stage". The question is the one bold element; setup stays quiet.
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gabarito:wght@600;800&family=Atkinson+Hyperlegible:wght@400;700&display=swap');
:root { --cobalt:#2438E8; --ink:#0E1445; --marker:#FFD23F; --mist:#EDF0FF; }
.stApp, .stApp p, .stApp label, .stApp button, .stApp textarea { font-family:'Atkinson Hyperlegible', Verdana, sans-serif; }
.stApp h1, .stage .q, .stage .big { font-family:'Gabarito', 'Trebuchet MS', sans-serif; }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:900px; padding-top:3.5rem; }
section[data-testid="stSidebar"] { background:var(--mist); }
section[data-testid="stSidebar"] h1, section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label { color:var(--ink); }
section[data-testid="stSidebar"] h1 { font-size:1.9rem; line-height:1.1; padding:0 0 .4rem; }
.byline { margin-bottom:1.2rem; }
.byline b { background:linear-gradient(transparent 55%, var(--marker) 55%); }

.stage { position:relative; background:var(--cobalt); border-radius:24px; padding:clamp(1.5rem,4vw,3rem);
  min-height:340px; display:flex; flex-direction:column; justify-content:space-between; gap:2rem; margin-bottom:2.2rem; }
.stage:after { content:""; position:absolute; left:3rem; bottom:-22px; border-top:23px solid var(--cobalt);
  border-right:30px solid transparent; }
.stage .meta { display:flex; justify-content:space-between; flex-wrap:wrap; gap:.6rem; }
.stage .meta span { color:#fff; }
.stage .meta .topic { background:var(--marker); color:var(--ink); border-radius:6px; padding:.15rem .7rem; font-weight:700; }
.stApp .stage .q { color:#fff; font-size:clamp(1.5rem,3.2vw,2.4rem); font-weight:600; line-height:1.25; margin:0; overflow-wrap:anywhere; }
.stApp .stage .big { color:#fff; font-size:clamp(2.2rem,5vw,4rem); font-weight:800; line-height:1.05; margin:0; }
.stApp .stage .sub { color:#fff; font-size:1.1rem; margin:0; max-width:44ch; }
.track { display:flex; gap:6px; }
.track i { flex:1; height:8px; border-radius:4px; background:rgba(255,255,255,.28); }
.track i.done { background:#fff; }
.track i.now { background:var(--marker); }

.stApp textarea { font-size:1.05rem; }
.stApp button[kind="primary"], .stApp button[kind="secondary"] { border-radius:10px; min-height:2.9rem; font-weight:700; }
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


# SIDEBAR: everything inside this block appears in the left panel
with st.sidebar:
    st.title("AI Interview Assistant")
    st.markdown('<p class="byline">Created by <b>HARINI</b></p>', unsafe_allow_html=True)

    # DROP-DOWN: returns the one item selected from the list
    role = st.selectbox("Job role",
                        ["Python Developer", "Java Developer", "Data Analyst", "Full Stack Developer"])

    # OPTION SELECTION: all choices stay visible, only one can be picked
    level = st.radio("Experience level", ["Fresher", "1-3 years", "3+ years"])

    count = st.slider("Number of questions", 3, 10, 5)
    clicked = st.button("Start interview", type="primary", width="stretch")

if clicked:
    try:
        # LOADING ICON: spins while the indented code is running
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
        '<div class="stage"><p class="big">Ready when<br>you are.</p>'
        '<p class="sub">Choose a role and level in the sidebar, then select Start interview. '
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

import streamlit as st
from groq import Groq

st.set_page_config(page_title ="Interview_assistance_AI ")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by HARINI")
role = st.selectbox("job_role",["python developer","java developer","Data Analyst","Full Stack developer"])
key = st.secrets["Interview_assistance_key"]
client = Groq(api_key = key)

prompt = "Generate 5 interview questions for the role of "+ role

if st.button("Generate Response"):
  response = client.chat.completions.create(

  model = "openai/gpt-oss-120b",
  messages=[{"role":"system","content":"You are a 10 years experienced Technical interviewer"},
              {"role":"user","content":prompt} ],
    temperature = 0.7)
  output = response.choices[0].message.content
  st.write(output)


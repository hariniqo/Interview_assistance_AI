<p align="center"><img src="assets/banner.svg" alt="AI Interview Assistant" width="100%"></p>

<p align="center">
  <a href="https://interviewassistanceai-8jsdmsyksang65j55pkwer.streamlit.app/"><img src="https://img.shields.io/badge/Live_Demo-Open_App-2438E8?style=for-the-badge&logo=streamlit&logoColor=white" alt="Live demo"></a>
  <img src="https://img.shields.io/badge/Python-3.10+-0E1445?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Groq-gpt--oss--120b-FFD23F?style=for-the-badge" alt="Groq">
</p>

## About

AI Interview Assistant is a Streamlit app for practising technical interviews. Choose a job role and experience level, and an AI interviewer asks you questions one at a time.

## How it works

<p align="center"><img src="assets/flow.svg" alt="How it works" width="100%"></p>

## Features

| Feature | What it does |
|---|---|
| Role selection | Python, Java, Data Analyst, Full Stack |
| Experience levels | Fresher, 1-3 years, 3+ years |
| Question count | 3 to 10 per interview |
| Progress bar | Shows the current and answered questions |
| Answer hints | Explains what a strong answer covers |
| Download | Saves questions, answers and hints as a text file |

## Tech stack

- **Frontend:** Streamlit with custom CSS
- **AI model:** `openai/gpt-oss-120b` on Groq
- **Language:** Python

## Run locally

```bash
git clone <your-repository-url>
cd <your-repository-folder>
pip install -r requirements.txt
```

Create `.streamlit/secrets.toml`:

```toml
Interview_assistance_key = "your_groq_api_key"
```

Start the app:

```bash
streamlit run app.py
```

> Never commit `secrets.toml`. Add it to `.gitignore`.

## Project structure

```
├── app.py
├── requirements.txt
├── README.md
├── assets/
│   ├── banner.svg
│   └── flow.svg
└── .streamlit/
    └── config.toml
```

<details>
<summary><b>Future improvements</b></summary>

- AI feedback and scoring for each answer
- Voice-based answers
- More job roles

</details>

## Author

**Harini** · [GitHub](https://github.com/hariniqo)

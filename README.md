<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0E1445,100:2438E8&height=220&section=header&text=AI%20Interview%20Assistant&fontSize=48&fontColor=ffffff&fontAlignY=38&desc=Practise%20technical%20interviews%2C%20one%20question%20at%20a%20time&descSize=18&descAlignY=60&animation=fadeIn" width="100%" alt="AI Interview Assistant">

<img src="https://readme-typing-svg.demolab.com?font=Gabarito&weight=600&size=24&duration=2800&pause=900&color=2438E8&center=true&vCenter=true&width=600&lines=Pick+your+job+role;Answer+like+it's+the+real+interview;Check+what+a+strong+answer+covers;Download+your+practice+notes" alt="Pick a role, answer, check the hint, download your notes">

<br>

[![Live Demo](https://img.shields.io/badge/Live_Demo-Try_it_now-FFD23F?style=for-the-badge&logo=streamlit&logoColor=0E1445)](https://interviewassistanceai-8jsdmsyksang65j55pkwer.streamlit.app/)

![Python](https://img.shields.io/badge/Python-0E1445?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-2438E8?style=flat-square&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--120b-0E1445?style=flat-square)

</div>

---

🚀 **Live app:** [Try AI Interview Assistant](https://interviewassistanceai-8jsdmsyksang65j55pkwer.streamlit.app/)

## ✨ Features

<table>
<tr>
<td width="50%" valign="top">

### 🎯 Targeted questions
Choose from Python Developer, Java Developer, Data Analyst or Full Stack Developer.

</td>
<td width="50%" valign="top">

### 📈 Your level
Practise as a fresher, with 1-3 years or with 3+ years of experience.

</td>
</tr>
<tr>
<td valign="top">

### 💬 One at a time
Answer 3 to 10 questions, with a progress bar and your answers kept as you move.

</td>
<td valign="top">

### 💡 Hints and notes
See what a strong answer covers, then download your questions, answers and hints.

</td>
</tr>
</table>

## 🔄 How it works

```mermaid
flowchart LR
    A([Choose role and level]) --> B([Start interview])
    B --> C[Groq model writes questions]
    C --> D[Type your answer]
    D --> E[Check the hint]
    E -->|Next question| D
    E --> F([Download notes])
```

## 🛠️ Tech stack

| Layer | Technology |
|:--|:--|
| Interface | Streamlit with custom CSS |
| AI model | `openai/gpt-oss-120b` |
| Inference | Groq API |
| Language | Python |

## 🚀 Quick start

**1. Clone and install**

```bash
git clone https://github.com/hariniqo/Interview_assistance_AI.git
cd Interview_assistance_AI
pip install -r requirements.txt
```

**2. Add your API key** in `.streamlit/secrets.toml`

```toml
Interview_assistance_key = "your_groq_api_key"
```

**3. Run**

```bash
streamlit run app.py
```

> [!IMPORTANT]
> Never commit `secrets.toml`. On Streamlit Community Cloud, add the key in the app's **Secrets** settings.

## 🗺️ Roadmap

- [x] Role and experience level selection
- [x] One-question-at-a-time interview
- [x] Answer hints and download
- [ ] AI feedback and scoring
- [ ] Voice answers
- [ ] More job roles

## 👩‍💻 Author

<div align="center">

**Harini**<br>
B.Tech Artificial Intelligence & Data Science

[![GitHub](https://img.shields.io/badge/GitHub-hariniqo-0E1445?style=for-the-badge&logo=github)](https://github.com/hariniqo)

⭐ **Star this repository if it helped you prepare.**

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2438E8,100:0E1445&height=110&section=footer" width="100%" alt="">

</div>

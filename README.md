# 🤖 Resume–Job Matcher (FastAPI + Streamlit)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Sentence-Transformers](https://img.shields.io/badge/Sentence--Transformers-MiniLM-yellow)
![OpenAI](https://img.shields.io/badge/OpenAI-gpt--4o--mini-412991?logo=openai&logoColor=white)

Upload a **PDF resume** and paste a **job description**. The service scores how well the candidate matches on a 0–10 scale, using two complementary methods:

1. **Semantic similarity:** cosine similarity between `all-MiniLM-L6-v2` sentence embeddings of the resume and the job description (fast, local, deterministic).
2. **LLM judgment (optional):** `gpt-4o-mini` reads both texts and returns a 0–10 fit score.

## Architecture

```
Streamlit UI (streamlitapp.py) ──POST /rank_resume──► FastAPI (api.py)
                                                        ├─ resume_parser.py  : PDF → text (pdfplumber)
                                                        └─ Job_matcher.py    : embedding score + GPT score
```

## Setup

```bash
git clone https://github.com/ahmedashrafabdeltawab/resume-job-matcher.git
cd resume-job-matcher
pip install -r requirements.txt
cp .env.example .env    # OPENAI_API_KEY (needed only for the GPT score)
```

## Run

```bash
uvicorn api:app --reload          # API on http://127.0.0.1:8000  (docs at /docs)
streamlit run streamlitapp.py     # UI
```

**API example**

```bash
curl -X POST http://127.0.0.1:8000/rank_resume \
  -F "file=@resume.pdf" \
  -F "job_description=Data Scientist with Python, ML and NLP experience" \
  -F "use_gpt=true"
```

```json
{ "embedding_score": 6.12, "gpt_score": 7.0, "resume_text": "..." }
```

(The values above only illustrate the response format.)

## Future improvements

- Section-aware parsing (skills, experience, education) and per-section scores
- Batch ranking of many resumes against one job
- Keyword gap analysis ("missing skills")

## Author

**Ahmed Ashraf AbdelTawab**, AI Engineer · [LinkedIn](https://www.linkedin.com/in/ahmed-ashraf-aa00b5304) · [Kaggle](https://www.kaggle.com/ahmedashraf299)

MIT License.

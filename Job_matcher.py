from openai import OpenAI 
from sentence_transformers import SentenceTransformer , util 

import os 
from dotenv import load_dotenv 

model = SentenceTransformer("all-MiniLM-L6-v2")                     #Convert text to embeddings
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def rank_resume(resume_text:str , job_description:str)->float:
    embeddings = model.encode([resume_text , job_description] , convert_to_tensor=True)
    score = util.cos_sim(embeddings[0], embeddings[1]).item()  # cosine similarity in [-1, 1]
    return round(score * 10, 2)


def gpt_rank_resume(resume_text:str , job_description:str)->float:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {
                    "role": "user",
                    "content": f"""
Here is a job description:

{job_description}

And here is a candidate resume:

{resume_text}

Please score this candidate from 0 to 10 based on how well they match the job. 
Only return the number without explanation.
""",
                },
            ],
            temperature=0.5,
        )

        score_text = response.choices[0].message.content.strip()
        print("=== GPT Response ===")
        print(score_text)

        # Extract number safely
        score = float(score_text.split()[0])
        return round(score, 2)
    except Exception as e:
        print("OpenAI error:", e)
        return -1.0

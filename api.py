from fastapi import FastAPI , UploadFile , File , Form 
from resume_parser import parse_resume 
from Job_matcher import gpt_rank_resume , rank_resume

app=FastAPI()


@app.post("/rank_resume")
async def rank_resume_api(file:UploadFile = File(...) , job_description:str = Form(...) , use_gpt:bool = Form(False)):
    pdf_bytes = await file.read()
    resume_text = parse_resume(pdf_bytes)
    
    #method using transformers 
    score = rank_resume(resume_text , job_description)
    
    #gpt score 
    gpt_score = None 
    if use_gpt:
        gpt_score = gpt_rank_resume(resume_text,job_description)
    return{
        "embedding_score":score , "gpt_score":gpt_score , "resume_text":resume_text[:1000]
        
    }
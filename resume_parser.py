import pdfplumber 
from io import BytesIO

#function read pdf
def parse_resume(pdf_bytes:bytes)->str: #hta5od bytes trg3 str data 
    with pdfplumber.open(BytesIO(pdf_bytes)) as pdf:
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)
    return text 


from pydantic import BaseModel

class ResumeData(BaseModel):
    resume:str
    job:str
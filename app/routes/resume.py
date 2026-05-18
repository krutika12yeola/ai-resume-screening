from fastapi import APIRouter
from app.models.schema import ResumeData
from app.services.ai_service import check_match

router=APIRouter()

@router.post("/screen")

def screen(data:ResumeData):

    result=check_match(
    data.resume,
    data.job
    )

    return result
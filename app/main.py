from fastapi import FastAPI
from app.routes.resume import router

app=FastAPI(
title="AI Resume Screening"
)

app.include_router(router)
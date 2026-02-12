from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import students, groups

# Создание таблиц БД
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Students and Groups API")

app.include_router(students.router)
app.include_router(groups.router)

@app.get("/")
def root():
    return {"message": "Student Groups API is running"}
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import services, schemas
from app.database import get_db
from typing import List

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    # Проверим, что email уникален (можно вынести в сервис)
    existing = services.get_all_students(db)
    if any(s.email == student.email for s in existing):
        raise HTTPException(status_code=400, detail="Email already registered")
    return services.create_new_student(db, student)

@router.get("/", response_model=List[schemas.StudentResponse])
def read_students(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    students = services.get_all_students(db, skip, limit)
    return students

@router.get("/{student_id}", response_model=schemas.StudentResponse)
def read_student(student_id: int, db: Session = Depends(get_db)):
    student = services.get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted = services.remove_student(db, student_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return None
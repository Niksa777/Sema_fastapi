from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import services, schemas
from app.database import get_db
from typing import List

router = APIRouter(prefix="/groups", tags=["Groups"])

@router.post("/", response_model=schemas.GroupResponse, status_code=status.HTTP_201_CREATED)
def create_group(group: schemas.GroupCreate, db: Session = Depends(get_db)):
    # Уникальность имени
    existing = services.get_all_groups(db)
    if any(g.name == group.name for g in existing):
        raise HTTPException(status_code=400, detail="Group name already exists")
    return services.create_new_group(db, group)

@router.get("/", response_model=List[schemas.GroupResponse])
def read_groups(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return services.get_all_groups(db, skip, limit)

@router.get("/{group_id}", response_model=schemas.GroupResponse)
def read_group(group_id: int, db: Session = Depends(get_db)):
    group = services.get_group_by_id(db, group_id)
    if not group:
        raise HTTPException(status_code=404, detail="Group not found")
    return group

@router.delete("/{group_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_group(group_id: int, db: Session = Depends(get_db)):
    deleted = services.remove_group(db, group_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Group not found")
    return None

# ----- Управление участниками -----
@router.post("/add-student", status_code=status.HTTP_200_OK)
def add_student_to_group(payload: schemas.StudentGroupAction, db: Session = Depends(get_db)):
    success = services.enroll_student_to_group(db, payload.student_id, payload.group_id)
    if not success:
        raise HTTPException(status_code=400, detail="Cannot add student (student/group not exists or already member)")
    return {"message": "Student added to group"}

@router.delete("/remove-student", status_code=status.HTTP_200_OK)
def remove_student_from_group(payload: schemas.StudentGroupAction, db: Session = Depends(get_db)):
    success = services.expel_student_from_group(db, payload.student_id, payload.group_id)
    if not success:
        raise HTTPException(status_code=400, detail="Cannot remove student (not a member or invalid ids)")
    return {"message": "Student removed from group"}

@router.get("/{group_id}/students", response_model=List[schemas.StudentResponse])
def get_students_in_group(group_id: int, db: Session = Depends(get_db)):
    students = services.list_students_in_group(db, group_id)
    return students

@router.post("/transfer", status_code=status.HTTP_200_OK)
def transfer_student(payload: schemas.StudentTransfer, db: Session = Depends(get_db)):
    success = services.transfer_student_between_groups(db, payload)
    if not success:
        raise HTTPException(status_code=400, detail="Transfer failed (check ids and memberships)")
    return {"message": "Student transferred successfully"}
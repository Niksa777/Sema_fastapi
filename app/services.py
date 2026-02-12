from sqlalchemy.orm import Session
from app import crud, schemas
from typing import List


def get_student_by_id(db: Session, student_id: int):
    return crud.get_student(db, student_id)

def create_new_student(db: Session, student_data: schemas.StudentCreate):
    return crud.create_student(db, student_data)

def remove_student(db: Session, student_id: int):
    return crud.delete_student(db, student_id)

def get_all_students(db: Session, skip: int = 0, limit: int = 100):
    return crud.get_students(db, skip, limit)

def create_new_group(db: Session, group_data: schemas.GroupCreate):
    return crud.create_group(db, group_data)

def remove_group(db: Session, group_id: int):
    return crud.delete_group(db, group_id)

def get_all_groups(db: Session, skip: int = 0, limit: int = 100):
    return crud.get_groups(db, skip, limit)

def get_group_by_id(db: Session, group_id: int):
    return crud.get_group(db, group_id)

def enroll_student_to_group(db: Session, student_id: int, group_id: int):
    return crud.add_student_to_group(db, student_id, group_id)

def expel_student_from_group(db: Session, student_id: int, group_id: int):
    return crud.remove_student_from_group(db, student_id, group_id)

def list_students_in_group(db: Session, group_id: int):
    return crud.get_students_in_group(db, group_id)

def transfer_student_between_groups(db: Session, transfer: schemas.StudentTransfer):
    return crud.transfer_student(db, transfer.student_id, transfer.from_group_id, transfer.to_group_id)
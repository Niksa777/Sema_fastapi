from sqlalchemy.orm import Session
from app import models, schemas
from typing import List, Optional

# ---------- Студенты ----------
def get_student(db: Session, student_id: int) -> Optional[models.Student]:
    return db.query(models.Student).filter(models.Student.id == student_id).first()

def get_students(db: Session, skip: int = 0, limit: int = 100) -> List[models.Student]:
    return db.query(models.Student).offset(skip).limit(limit).all()

def create_student(db: Session, student: schemas.StudentCreate) -> models.Student:
    db_student = models.Student(name=student.name, email=student.email)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

def delete_student(db: Session, student_id: int) -> bool:
    db_student = get_student(db, student_id)
    if db_student:
        db.delete(db_student)
        db.commit()
        return True
    return False

# ---------- Группы ----------
def get_group(db: Session, group_id: int) -> Optional[models.Group]:
    return db.query(models.Group).filter(models.Group.id == group_id).first()

def get_groups(db: Session, skip: int = 0, limit: int = 100) -> List[models.Group]:
    return db.query(models.Group).offset(skip).limit(limit).all()

def create_group(db: Session, group: schemas.GroupCreate) -> models.Group:
    db_group = models.Group(name=group.name)
    db.add(db_group)
    db.commit()
    db.refresh(db_group)
    return db_group

def delete_group(db: Session, group_id: int) -> bool:
    db_group = get_group(db, group_id)
    if db_group:
        db.delete(db_group)
        db.commit()
        return True
    return False

# ---------- Связи ----------
def add_student_to_group(db: Session, student_id: int, group_id: int) -> bool:
    student = get_student(db, student_id)
    group = get_group(db, group_id)
    if not student or not group:
        return False
    if group in student.groups:
        return False   # уже состоит
    student.groups.append(group)
    db.commit()
    return True

def remove_student_from_group(db: Session, student_id: int, group_id: int) -> bool:
    student = get_student(db, student_id)
    group = get_group(db, group_id)
    if not student or not group:
        return False
    if group not in student.groups:
        return False
    student.groups.remove(group)
    db.commit()
    return True

def get_students_in_group(db: Session, group_id: int) -> List[models.Student]:
    group = get_group(db, group_id)
    if not group:
        return []
    return group.students

def transfer_student(db: Session, student_id: int, from_group_id: int, to_group_id: int) -> bool:
    # Проверяем, что студент состоит в from_group и не состоит в to_group
    student = get_student(db, student_id)
    from_group = get_group(db, from_group_id)
    to_group = get_group(db, to_group_id)
    if not student or not from_group or not to_group:
        return False
    if from_group not in student.groups:
        return False
    if to_group in student.groups:
        return False   # уже в целевой группе
    student.groups.remove(from_group)
    student.groups.append(to_group)
    db.commit()
    return True
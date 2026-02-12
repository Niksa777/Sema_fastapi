from pydantic import BaseModel, EmailStr, field_serializer
from typing import List, Optional

# ---------- Студенты ----------
class StudentBase(BaseModel):
    name: str
    email: EmailStr

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    groups: List[int] = []   # здесь будут ID групп

    @field_serializer('groups')
    def serialize_groups(self, groups, _info):
        """Преобразует список SQLAlchemy-объектов Group в список их ID"""
        if groups and hasattr(groups, '__iter__'):
            return [g.id for g in groups]
        return []

    class Config:
        from_attributes = True   # разрешает работу с SQLAlchemy моделями

# ---------- Группы ----------
class GroupBase(BaseModel):
    name: str

class GroupCreate(GroupBase):
    pass

class GroupResponse(GroupBase):
    id: int
    students: List[int] = []   # список ID студентов

    @field_serializer('students')
    def serialize_students(self, students, _info):
        if students and hasattr(students, '__iter__'):
            return [s.id for s in students]
        return []

    class Config:
        from_attributes = True

# ---------- Для добавления/удаления ----------
class StudentGroupAction(BaseModel):
    student_id: int
    group_id: int

class StudentTransfer(BaseModel):
    student_id: int
    from_group_id: int
    to_group_id: int
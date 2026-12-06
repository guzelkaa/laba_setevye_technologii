from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from database.connection import get_session
from models import Course, CourseUpdate

router = APIRouter(prefix="/api/catalog", tags=["К2 Каталог курсов"])


@router.post("/courses", response_model=Course)
def create_course(course: Course, session: Session = Depends(get_session)):
    session.add(course)
    session.commit()
    session.refresh(course)
    return course


@router.get("/courses", response_model=list[Course])
def list_courses(session: Session = Depends(get_session)):
    return session.exec(select(Course)).all()


@router.get("/courses/{course_id}", response_model=Course)
def get_course(course_id: int, session: Session = Depends(get_session)):
    course = session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Курс не найден")
    return course


@router.put("/courses/{course_id}", response_model=Course)
def update_course(
    course_id: int, new_data: CourseUpdate, session: Session = Depends(get_session)
):
    course = session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Курс не найден")
    data = new_data.model_dump(exclude_unset=True)
    for key, value in data.items():
        setattr(course, key, value)
    session.add(course)
    session.commit()
    session.refresh(course)
    return course


@router.delete("/courses/{course_id}")
def delete_course(course_id: int, session: Session = Depends(get_session)):
    course = session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Курс не найден")
    session.delete(course)
    session.commit()
    return {"message": "Курс удалён"}
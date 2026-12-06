from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database.connection import get_session
from models import Course

router = APIRouter(prefix="/api/catalog", tags=["К2 Каталог курсов"])


@router.post("/courses", response_model=Course)
def create_course(course: Course, session: Session = Depends(get_session)):
    session.add(course)
    session.commit()
    session.refresh(course)
    return course


@router.get("/courses", response_model=list[Course])
def list_courses(session: Session = Depends(get_session)):
    return session.exec(select(Course).where(Course.is_active == True)).all()


@router.get("/courses/{course_id}", response_model=Course)
def get_course(course_id: int, session: Session = Depends(get_session)):
    course = session.get(Course, course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Курс не найден")
    return course

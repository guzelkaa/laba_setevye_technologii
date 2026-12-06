from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import CourseProgress

router = APIRouter(prefix="/api/progress", tags=["К4 Прогресс"])


@router.post("/", response_model=CourseProgress)
def update_progress(data: CourseProgress, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/", response_model=list[CourseProgress])
def list_progress(session: Session = Depends(get_session)):
    return session.exec(select(CourseProgress)).all()

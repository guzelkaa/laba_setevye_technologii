from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import Assignment

router = APIRouter(prefix="/api/assignments", tags=["К3 Назначение обучения"])


@router.post("/", response_model=Assignment)
def create_assignment(data: Assignment, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/", response_model=list[Assignment])
def list_assignments(session: Session = Depends(get_session)):
    return session.exec(select(Assignment)).all()

from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import TestAttempt

router = APIRouter(prefix="/api/tests", tags=["К5 Тестирование"])


@router.post("/attempts", response_model=TestAttempt)
def submit_attempt(data: TestAttempt, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/attempts", response_model=list[TestAttempt])
def list_attempts(session: Session = Depends(get_session)):
    return session.exec(select(TestAttempt)).all()

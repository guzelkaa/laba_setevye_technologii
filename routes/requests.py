from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import TrainingRequest

router = APIRouter(prefix="/api/requests", tags=["К7 Запросы на обучение"])


@router.post("/", response_model=TrainingRequest)
def create_request(data: TrainingRequest, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/", response_model=list[TrainingRequest])
def list_requests(session: Session = Depends(get_session)):
    return session.exec(select(TrainingRequest)).all()

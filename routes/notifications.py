from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import Notification

router = APIRouter(prefix="/api/notifications", tags=["К8 Уведомления"])


@router.post("/", response_model=Notification)
def create_notification(data: Notification, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/", response_model=list[Notification])
def list_notifications(session: Session = Depends(get_session)):
    return session.exec(select(Notification)).all()

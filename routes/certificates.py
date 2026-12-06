from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models import Certificate

router = APIRouter(prefix="/api/certificates", tags=["К6 Сертификация"])


@router.post("/", response_model=Certificate)
def issue_certificate(data: Certificate, session: Session = Depends(get_session)):
    session.add(data)
    session.commit()
    session.refresh(data)
    return data


@router.get("/", response_model=list[Certificate])
def list_certificates(session: Session = Depends(get_session)):
    return session.exec(select(Certificate)).all()

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from database.connection import get_session
from models import User

router = APIRouter(prefix="/api/auth", tags=["К1 Учётные записи"])


@router.post("/register", response_model=User)
def register(user: User, session: Session = Depends(get_session)):
    existing = session.exec(select(User).where(User.email == user.email)).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email уже зарегистрирован")
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@router.get("/users", response_model=list[User])
def list_users(session: Session = Depends(get_session)):
    return session.exec(select(User)).all()

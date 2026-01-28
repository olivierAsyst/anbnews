from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Path
from sqlalchemy.orm import Session
from starlette import status

from database import SessionLocal
from models import Articles
from routers.auth import get_current_user

router = APIRouter(
    prefix="/admin",
    tags=["admin"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/article", status_code=status.HTTP_200_OK)
async def read_all(user: user_dependency, db: db_dependency):
    if user is None or user.get('role') != 'admin':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Échec de l\'authentification')
    return db.query(Articles).all()

@router.delete("/article/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_article_admin(user: user_dependency, db: db_dependency, article_id: int = Path(gt=0)):
    if user is None or user.get('role') != 'admin':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Échec de l\'authentification')
    article_model = db.query(Articles).filter(Articles.id == article_id).first()
    if article_model is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Article n\'existe pas')
    db.query(Articles).filter(Articles.id == article_id).delete()
    db.commit()


























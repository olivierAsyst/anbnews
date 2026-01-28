from fastapi import Depends, HTTPException, Path, APIRouter
from typing import Annotated

from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from starlette import status

from models import Articles
from database import SessionLocal
from .auth import get_current_user

router = APIRouter(
    prefix="/articles",
    tags=["articles"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

class ArticleRequest(BaseModel):
    title: str = Field(min_length=3)
    content: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0,lt=6)
    published: bool

# @router.get("/", status_code=status.HTTP_200_OK)
# async def read_all(user: user_dependency, db: db_dependency):
#     if user is None:
#         raise HTTPException(status_code=401, detail = 'Échec de l\'authentification')
#     return db.query(Articles).all()

@router.get("/by_user_authenticated", status_code=status.HTTP_200_OK)
async def read_all_by_user(user: user_dependency, db: db_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail = 'Échec de l\'authentification')
    return db.query(Articles).filter(Articles.owner_id == user.get("id")).all()

@router.get("/{article_id}", status_code=status.HTTP_200_OK)
async def read_one(user: user_dependency, db: db_dependency, article_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail = 'Échec de l\'authentification')
    # article_model = db.query(Articles).filter(Articles.id == article_id).first()
    article_model = (db.query(Articles)
                     .filter(Articles.id == article_id).filter(Articles.owner_id == user.get('id')).first())
    if article_model is not None:
        return article_model
    raise HTTPException(status_code=404, detail = 'Aucun Article')

@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_article(
        user: user_dependency,
        db: db_dependency,
        article_request: ArticleRequest):
    if user is None:
        raise HTTPException(status_code=401, detail = 'Échec de l\'authentification')
    article_model = Articles(**article_request.model_dump(), owner_id=user.get('id'))

    db.add(article_model)
    db.commit()

@router.put("/{article_id}", status_code=status.HTTP_200_OK)
async def update_article(
        user: user_dependency,
        db: db_dependency,
        article_request: ArticleRequest,
        article_id: int = Path(gt=0)):

    if user is None:
        raise HTTPException(status_code=401, detail='Échec de l\'authentification')

    article_model = (db.query(Articles)
                     .filter(Articles.id == article_id).filter(Articles.owner_id == user.get('id')).first())
    if article_model is None:
        raise HTTPException(status_code=404, detail = 'Cet article n\'existe pas ou ne vous appartient pas')
    article_model.title = article_request.title
    article_model.content = article_request.content
    article_model.priority = article_request.priority
    article_model.published = article_request.published

    db.add(article_model)
    db.commit()

@router.delete("/{article_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_article(user: user_dependency, db: db_dependency, article_id: int = Path(gt=0)):
    if user is None:
        raise HTTPException(status_code=401, detail='Échec de l\'authentification')
    article_model = (db.query(Articles)
                     .filter(Articles.id == article_id).filter(Articles.owner_id == user.get('id')).first())
    if article_model is None:
        raise HTTPException(status_code=404, detail = 'Cet article n\'existe pas ou ne vous appartient pas')
    db.query(Articles).filter(Articles.id == article_id).delete()
    db.commit()
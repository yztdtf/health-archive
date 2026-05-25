from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import Institution
from app.schemas import InstitutionOut
from app.auth import get_current_user

router = APIRouter(prefix="/api/institutions", tags=["体检机构"])


@router.get("/", response_model=List[InstitutionOut])
def list_institutions(db: Session = Depends(get_db), _=Depends(get_current_user)):
    return db.query(Institution).order_by(Institution.id).all()

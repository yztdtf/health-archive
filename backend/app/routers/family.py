from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import User, FamilyRelation
from app.schemas import FamilyRelationCreate, FamilyRelationOut
from app.auth import get_current_user

router = APIRouter(prefix="/api/family", tags=["亲属绑定"])


@router.post("/", response_model=dict)
def create_relation(
    data: FamilyRelationCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    relative = db.query(User).filter(User.username == data.relative_username).first()
    if not relative:
        raise HTTPException(status_code=404, detail="该用户不存在")
    if relative.id == current_user.id:
        raise HTTPException(status_code=400, detail="不能绑定自己")

    existing = db.query(FamilyRelation).filter(
        ((FamilyRelation.user_id == current_user.id) & (FamilyRelation.relative_id == relative.id)) |
        ((FamilyRelation.relative_id == current_user.id) & (FamilyRelation.user_id == relative.id)),
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="已存在绑定关系")

    rel = FamilyRelation(
        user_id=current_user.id,
        relative_id=relative.id,
        relation_type=data.relation_type,
        status="pending",
    )
    db.add(rel)
    db.commit()
    return {"message": "绑定请求已发送"}


@router.get("/", response_model=List[FamilyRelationOut])
def list_relations(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    relations = db.query(FamilyRelation).filter(
        (FamilyRelation.user_id == current_user.id) |
        (FamilyRelation.relative_id == current_user.id)
    ).all()

    result = []
    for rel in relations:
        user = db.query(User).get(rel.user_id)
        relative = db.query(User).get(rel.relative_id)
        result.append(FamilyRelationOut(
            id=rel.id,
            user_id=rel.user_id,
            relative_id=rel.relative_id,
            user_name=user.real_name or user.username if user else None,
            relative_name=relative.real_name or relative.username if relative else None,
            relative_username=relative.username if relative else None,
            relation_type=rel.relation_type,
            status=rel.status,
            created_at=rel.created_at,
        ))
    return result


@router.get("/pending", response_model=List[FamilyRelationOut])
def list_pending(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    relations = db.query(FamilyRelation).filter(
        FamilyRelation.relative_id == current_user.id,
        FamilyRelation.status == "pending",
    ).all()

    result = []
    for rel in relations:
        user = db.query(User).get(rel.user_id)
        result.append(FamilyRelationOut(
            id=rel.id,
            user_id=rel.user_id,
            relative_id=rel.relative_id,
            user_name=user.real_name or user.username if user else None,
            relative_name=current_user.real_name or current_user.username,
            relative_username=current_user.username,
            relation_type=rel.relation_type,
            status=rel.status,
            created_at=rel.created_at,
        ))
    return result


@router.put("/{relation_id}/accept")
def accept_relation(
    relation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rel = db.query(FamilyRelation).filter(
        FamilyRelation.id == relation_id,
        FamilyRelation.relative_id == current_user.id,
    ).first()
    if not rel:
        raise HTTPException(status_code=404, detail="绑定请求不存在")

    rel.status = "accepted"
    db.commit()
    return {"message": "已接受绑定"}


@router.put("/{relation_id}/reject")
def reject_relation(
    relation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rel = db.query(FamilyRelation).filter(
        FamilyRelation.id == relation_id,
        FamilyRelation.relative_id == current_user.id,
    ).first()
    if not rel:
        raise HTTPException(status_code=404, detail="绑定请求不存在")

    rel.status = "rejected"
    db.commit()
    return {"message": "已拒绝绑定"}


@router.delete("/{relation_id}")
def delete_relation(
    relation_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rel = db.query(FamilyRelation).filter(
        FamilyRelation.id == relation_id,
        (FamilyRelation.user_id == current_user.id) | (FamilyRelation.relative_id == current_user.id),
    ).first()
    if not rel:
        raise HTTPException(status_code=404, detail="绑定关系不存在")

    db.delete(rel)
    db.commit()
    return {"message": "绑定关系已解除"}

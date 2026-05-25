from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database import get_db
from app.models import (
    User, CheckupReport, CheckupResult, CheckupItem,
    CheckupCategory, FamilyRelation,
)
from app.schemas import TrendData, ItemOut, CategoryOut
from app.auth import get_current_user

router = APIRouter(prefix="/api/visualization", tags=["数据可视化"])


@router.get("/categories", response_model=List[CategoryOut])
def list_categories(db: Session = Depends(get_db)):
    return db.query(CheckupCategory).order_by(CheckupCategory.sort_order).all()


@router.get("/items", response_model=List[ItemOut])
def list_items(
    category_id: Optional[int] = None,
    db: Session = Depends(get_db),
):
    q = db.query(CheckupItem).filter(CheckupItem.item_type == "quantitative")
    if category_id:
        q = q.filter(CheckupItem.category_id == category_id)

    items = q.all()
    result = []
    for item in items:
        result.append(ItemOut(
            id=item.id,
            category_id=item.category_id,
            category_name=item.category.name if item.category else None,
            name=item.name,
            unit=item.unit,
            reference_low=item.reference_low,
            reference_high=item.reference_high,
            description=item.description,
            item_type=item.item_type,
        ))
    return result


@router.get("/trend/{item_id}", response_model=TrendData)
def get_trend(
    item_id: int,
    user_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    target_id = user_id or current_user.id

    if target_id != current_user.id and current_user.role != "admin":
        rel = db.query(FamilyRelation).filter(
            ((FamilyRelation.user_id == current_user.id) & (FamilyRelation.relative_id == target_id)) |
            ((FamilyRelation.relative_id == current_user.id) & (FamilyRelation.user_id == target_id)),
            FamilyRelation.status == "accepted",
        ).first()
        if not rel:
            raise HTTPException(status_code=403, detail="无权访问该用户的数据")

    item = db.query(CheckupItem).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="体检项目不存在")

    rows = (
        db.query(CheckupResult, CheckupReport)
        .join(CheckupReport, CheckupResult.report_id == CheckupReport.id)
        .filter(
            CheckupResult.item_id == item_id,
            CheckupReport.user_id == target_id,
            CheckupResult.value_numeric.isnot(None),
        )
        .order_by(CheckupReport.checkup_date)
        .all()
    )

    return TrendData(
        dates=[row.CheckupReport.checkup_date.isoformat() for row in rows],
        values=[row.CheckupResult.value_numeric for row in rows],
        item_name=item.name,
        unit=item.unit,
        reference_low=item.reference_low,
        reference_high=item.reference_high,
    )

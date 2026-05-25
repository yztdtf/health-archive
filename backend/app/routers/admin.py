from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional, List

from app.database import get_db
from app.models import (
    User, CheckupReport, CheckupResult, CheckupItem,
    CheckupCategory, Institution,
)
from app.schemas import (
    UserOut, InstitutionOut, InstitutionCreate,
    ItemOut, ItemCreate, CategoryOut,
)
from app.auth import require_admin, hash_password

router = APIRouter(prefix="/api/admin", tags=["管理后台"])


@router.get("/stats")
def get_stats(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return {
        "user_count": db.query(User).filter(User.role == "user").count(),
        "report_count": db.query(CheckupReport).count(),
        "institution_count": db.query(Institution).count(),
        "item_count": db.query(CheckupItem).count(),
        "abnormal_count": db.query(CheckupResult).filter(CheckupResult.is_abnormal == True).count(),
    }


# ---- 用户管理 ----

@router.get("/users", response_model=List[UserOut])
def list_users(
    keyword: Optional[str] = None,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(User)
    if keyword:
        q = q.filter(
            User.username.contains(keyword) | User.real_name.contains(keyword)
        )
    return q.order_by(User.id).all()


@router.put("/users/{user_id}", response_model=UserOut)
def update_user(
    user_id: int,
    role: Optional[str] = Query(None),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    if role and role in ("user", "admin"):
        user.role = role
    db.commit()
    db.refresh(user)
    return user


@router.delete("/users/{user_id}")
def delete_user(
    user_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    if user.id == admin.id:
        raise HTTPException(status_code=400, detail="不能删除自己")
    db.delete(user)
    db.commit()
    return {"message": "用户已删除"}


@router.post("/users/reset-password")
def reset_password(
    user_id: int,
    new_password: str = Query(default="123456"),
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    user = db.query(User).get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    user.password_hash = hash_password(new_password)
    db.commit()
    return {"message": f"密码已重置为 {new_password}"}


# ---- 机构管理 ----

@router.get("/institutions", response_model=List[InstitutionOut])
def list_institutions(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return db.query(Institution).order_by(Institution.id).all()


@router.post("/institutions", response_model=InstitutionOut)
def create_institution(
    data: InstitutionCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    inst = Institution(**data.model_dump())
    db.add(inst)
    db.commit()
    db.refresh(inst)
    return inst


@router.put("/institutions/{inst_id}", response_model=InstitutionOut)
def update_institution(
    inst_id: int,
    data: InstitutionCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    inst = db.query(Institution).get(inst_id)
    if not inst:
        raise HTTPException(status_code=404, detail="机构不存在")
    for field, value in data.model_dump().items():
        setattr(inst, field, value)
    db.commit()
    db.refresh(inst)
    return inst


@router.delete("/institutions/{inst_id}")
def delete_institution(
    inst_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    inst = db.query(Institution).get(inst_id)
    if not inst:
        raise HTTPException(status_code=404, detail="机构不存在")
    db.delete(inst)
    db.commit()
    return {"message": "机构已删除"}


# ---- 体检项目管理 ----

@router.get("/categories", response_model=List[CategoryOut])
def list_categories(
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    return db.query(CheckupCategory).order_by(CheckupCategory.sort_order).all()


@router.get("/items", response_model=List[ItemOut])
def list_items(
    category_id: Optional[int] = None,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    q = db.query(CheckupItem)
    if category_id:
        q = q.filter(CheckupItem.category_id == category_id)
    items = q.order_by(CheckupItem.id).all()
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


@router.post("/items", response_model=dict)
def create_item(
    data: ItemCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    item = CheckupItem(**data.model_dump())
    db.add(item)
    db.commit()
    return {"id": item.id, "message": "项目已创建"}


@router.put("/items/{item_id}")
def update_item(
    item_id: int,
    data: ItemCreate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    item = db.query(CheckupItem).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="项目不存在")
    for field, value in data.model_dump().items():
        setattr(item, field, value)
    db.commit()
    return {"message": "项目已更新"}


@router.delete("/items/{item_id}")
def delete_item(
    item_id: int,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    item = db.query(CheckupItem).get(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="项目不存在")
    db.delete(item)
    db.commit()
    return {"message": "项目已删除"}

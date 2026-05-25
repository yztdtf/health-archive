from datetime import date, datetime
from typing import Optional, List
from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str
    real_name: Optional[str] = None
    gender: Optional[str] = "male"
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    id_card: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str = "user"


class UserOut(BaseModel):
    id: int
    username: str
    real_name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    id_card: Optional[str] = None
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    real_name: Optional[str] = None
    gender: Optional[str] = None
    birth_date: Optional[date] = None
    phone: Optional[str] = None
    id_card: Optional[str] = None


class InstitutionOut(BaseModel):
    id: int
    name: str
    address: Optional[str] = None
    phone: Optional[str] = None
    district: Optional[str] = None
    type: str

    class Config:
        from_attributes = True


class InstitutionCreate(BaseModel):
    name: str
    address: Optional[str] = None
    phone: Optional[str] = None
    district: Optional[str] = None
    type: str = "public"


class CategoryOut(BaseModel):
    id: int
    name: str
    sort_order: int

    class Config:
        from_attributes = True


class ItemOut(BaseModel):
    id: int
    category_id: int
    category_name: Optional[str] = None
    name: str
    unit: Optional[str] = None
    reference_low: Optional[float] = None
    reference_high: Optional[float] = None
    description: Optional[str] = None
    item_type: str

    class Config:
        from_attributes = True


class ItemCreate(BaseModel):
    category_id: int
    name: str
    unit: Optional[str] = None
    reference_low: Optional[float] = None
    reference_high: Optional[float] = None
    description: Optional[str] = None
    item_type: str = "quantitative"


class ResultCreate(BaseModel):
    item_id: int
    value_numeric: Optional[float] = None
    value_text: Optional[str] = None


class ResultOut(BaseModel):
    id: int
    item_id: int
    item_name: Optional[str] = None
    category_name: Optional[str] = None
    unit: Optional[str] = None
    reference_low: Optional[float] = None
    reference_high: Optional[float] = None
    value_numeric: Optional[float] = None
    value_text: Optional[str] = None
    is_abnormal: bool

    class Config:
        from_attributes = True


class ReportCreate(BaseModel):
    institution_id: Optional[int] = None
    checkup_date: date
    package_name: Optional[str] = None
    notes: Optional[str] = None
    results: List[ResultCreate]


class ReportOut(BaseModel):
    id: int
    user_id: int
    username: Optional[str] = None
    institution_id: Optional[int] = None
    institution_name: Optional[str] = None
    checkup_date: date
    package_name: Optional[str] = None
    notes: Optional[str] = None
    created_at: datetime
    result_count: int = 0
    abnormal_count: int = 0

    class Config:
        from_attributes = True


class ReportDetailOut(ReportOut):
    results: List[ResultOut] = []


class FamilyRelationCreate(BaseModel):
    relative_username: str
    relation_type: str


class FamilyRelationOut(BaseModel):
    id: int
    user_id: int
    relative_id: int
    user_name: Optional[str] = None
    relative_name: Optional[str] = None
    relative_username: Optional[str] = None
    relation_type: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class TrendData(BaseModel):
    dates: List[str]
    values: List[Optional[float]]
    item_name: str
    unit: Optional[str] = None
    reference_low: Optional[float] = None
    reference_high: Optional[float] = None

from datetime import datetime, date
from sqlalchemy import (
    Column, Integer, String, Float, Text, Date, DateTime,
    Enum, Boolean, ForeignKey
)
from sqlalchemy.orm import relationship
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    real_name = Column(String(50))
    gender = Column(Enum("male", "female"), default="male")
    birth_date = Column(Date)
    phone = Column(String(20))
    id_card = Column(String(18))
    role = Column(Enum("user", "admin"), default="user")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    reports = relationship("CheckupReport", back_populates="user", cascade="all, delete-orphan")


class FamilyRelation(Base):
    __tablename__ = "family_relations"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    relative_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    relation_type = Column(String(20), nullable=False)
    status = Column(Enum("pending", "accepted", "rejected"), default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", foreign_keys=[user_id])
    relative = relationship("User", foreign_keys=[relative_id])


class Institution(Base):
    __tablename__ = "institutions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    address = Column(String(255))
    phone = Column(String(20))
    district = Column(String(50))
    type = Column(Enum("public", "private"), default="public")
    created_at = Column(DateTime, default=datetime.utcnow)


class CheckupCategory(Base):
    __tablename__ = "checkup_categories"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    sort_order = Column(Integer, default=0)

    items = relationship("CheckupItem", back_populates="category", cascade="all, delete-orphan")


class CheckupItem(Base):
    __tablename__ = "checkup_items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    category_id = Column(Integer, ForeignKey("checkup_categories.id"), nullable=False)
    name = Column(String(100), nullable=False)
    unit = Column(String(20))
    reference_low = Column(Float)
    reference_high = Column(Float)
    description = Column(Text)
    item_type = Column(Enum("quantitative", "qualitative"), default="quantitative")

    category = relationship("CheckupCategory", back_populates="items")


class CheckupReport(Base):
    __tablename__ = "checkup_reports"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    institution_id = Column(Integer, ForeignKey("institutions.id", ondelete="SET NULL"), nullable=True)
    checkup_date = Column(Date, nullable=False)
    package_name = Column(String(50))
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="reports")
    institution = relationship("Institution")
    results = relationship("CheckupResult", back_populates="report", cascade="all, delete-orphan")


class CheckupResult(Base):
    __tablename__ = "checkup_results"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    report_id = Column(Integer, ForeignKey("checkup_reports.id", ondelete="CASCADE"), nullable=False)
    item_id = Column(Integer, ForeignKey("checkup_items.id"), nullable=False)
    value_numeric = Column(Float)
    value_text = Column(String(255))
    is_abnormal = Column(Boolean, default=False)

    report = relationship("CheckupReport", back_populates="results")
    item = relationship("CheckupItem")

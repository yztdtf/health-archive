from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, joinedload
from typing import Optional, List

from app.database import get_db
from app.models import User, CheckupReport, CheckupResult, CheckupItem, Institution, FamilyRelation
from app.schemas import ReportCreate, ReportOut, ReportDetailOut, ResultOut
from app.auth import get_current_user

router = APIRouter(prefix="/api/reports", tags=["体检报告"])


def _can_access_user(db: Session, current_user: User, target_user_id: int) -> bool:
    if current_user.id == target_user_id:
        return True
    if current_user.role == "admin":
        return True
    rel = db.query(FamilyRelation).filter(
        ((FamilyRelation.user_id == current_user.id) & (FamilyRelation.relative_id == target_user_id)) |
        ((FamilyRelation.relative_id == current_user.id) & (FamilyRelation.user_id == target_user_id)),
        FamilyRelation.status == "accepted",
    ).first()
    return rel is not None


@router.post("/", response_model=dict)
def create_report(
    data: ReportCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    report = CheckupReport(
        user_id=current_user.id,
        institution_id=data.institution_id,
        checkup_date=data.checkup_date,
        package_name=data.package_name,
        notes=data.notes,
    )
    db.add(report)
    db.flush()

    for r in data.results:
        if r.value_numeric is None and not r.value_text:
            continue
        item = db.query(CheckupItem).get(r.item_id)
        is_abnormal = False
        if item and r.value_numeric is not None:
            if item.reference_low is not None and r.value_numeric < item.reference_low:
                is_abnormal = True
            if item.reference_high is not None and r.value_numeric > item.reference_high:
                is_abnormal = True

        db.add(CheckupResult(
            report_id=report.id,
            item_id=r.item_id,
            value_numeric=r.value_numeric,
            value_text=r.value_text,
            is_abnormal=is_abnormal,
        ))

    db.commit()
    return {"id": report.id, "message": "报告创建成功"}


@router.get("/", response_model=List[ReportOut])
def list_reports(
    user_id: Optional[int] = Query(None),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    target_id = user_id or current_user.id
    if not _can_access_user(db, current_user, target_id):
        raise HTTPException(status_code=403, detail="无权访问该用户的报告")

    reports = (
        db.query(CheckupReport)
        .filter(CheckupReport.user_id == target_id)
        .order_by(CheckupReport.checkup_date.desc())
        .all()
    )

    result = []
    for rpt in reports:
        inst_name = rpt.institution.name if rpt.institution else None
        user = db.query(User).get(rpt.user_id)
        abnormal_count = sum(1 for r in rpt.results if r.is_abnormal)
        result.append(ReportOut(
            id=rpt.id,
            user_id=rpt.user_id,
            username=user.real_name or user.username if user else None,
            institution_id=rpt.institution_id,
            institution_name=inst_name,
            checkup_date=rpt.checkup_date,
            package_name=rpt.package_name,
            notes=rpt.notes,
            created_at=rpt.created_at,
            result_count=len(rpt.results),
            abnormal_count=abnormal_count,
        ))
    return result


@router.get("/{report_id}", response_model=ReportDetailOut)
def get_report(
    report_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    report = (
        db.query(CheckupReport)
        .options(joinedload(CheckupReport.results).joinedload(CheckupResult.item))
        .filter(CheckupReport.id == report_id)
        .first()
    )
    if not report:
        raise HTTPException(status_code=404, detail="报告不存在")
    if not _can_access_user(db, current_user, report.user_id):
        raise HTTPException(status_code=403, detail="无权访问该报告")

    inst_name = report.institution.name if report.institution else None
    user = db.query(User).get(report.user_id)
    results_out = []
    for r in report.results:
        results_out.append(ResultOut(
            id=r.id,
            item_id=r.item_id,
            item_name=r.item.name if r.item else None,
            category_name=r.item.category.name if r.item and r.item.category else None,
            unit=r.item.unit if r.item else None,
            reference_low=r.item.reference_low if r.item else None,
            reference_high=r.item.reference_high if r.item else None,
            value_numeric=r.value_numeric,
            value_text=r.value_text,
            is_abnormal=r.is_abnormal,
        ))

    abnormal_count = sum(1 for r in results_out if r.is_abnormal)
    return ReportDetailOut(
        id=report.id,
        user_id=report.user_id,
        username=user.real_name or user.username if user else None,
        institution_id=report.institution_id,
        institution_name=inst_name,
        checkup_date=report.checkup_date,
        package_name=report.package_name,
        notes=report.notes,
        created_at=report.created_at,
        result_count=len(results_out),
        abnormal_count=abnormal_count,
        results=results_out,
    )


@router.delete("/{report_id}")
def delete_report(
    report_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    report = db.query(CheckupReport).filter(CheckupReport.id == report_id).first()
    if not report:
        raise HTTPException(status_code=404, detail="报告不存在")
    if report.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="无权删除该报告")

    db.delete(report)
    db.commit()
    return {"message": "报告已删除"}

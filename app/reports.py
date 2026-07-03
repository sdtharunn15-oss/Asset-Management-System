from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.database import get_db
from app.dependencies import get_current_user
from app.models import Asset, Allocation

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


# ----------------------------------------
# Assets assigned to an employee
# ----------------------------------------
@router.get("/employee/{employee_id}")
def employee_assets(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Employees can only view their own assets
    if (
        current_user.role.lower() == "employee"
        and current_user.id != employee_id
    ):
        raise HTTPException(
            status_code=403,
            detail="You can only view your own assets."
        )

    allocations = (
        db.query(Allocation)
        .filter(
            Allocation.employee_id == employee_id,
            Allocation.allocation_status == "Assigned"
        )
        .all()
    )

    result = []

    for allocation in allocations:
        asset = db.query(Asset).filter(
            Asset.id == allocation.asset_id
        ).first()

        if asset:
            result.append({
                "asset_id": asset.id,
                "asset_name": asset.asset_name,
                "asset_type": asset.asset_type,
                "asset_tag": asset.asset_tag,
                "status": asset.status
            })

    return result


# ----------------------------------------
# Search by Asset Name or Asset Tag
# ----------------------------------------
@router.get("/search")
def search_assets(
    search: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    assets = db.query(Asset).filter(
        Asset.is_deleted == False,
        or_(
            Asset.asset_name.ilike(f"%{search}%"),
            Asset.asset_tag.ilike(f"%{search}%")
        )
    ).all()

    return assets


# ----------------------------------------
# Filter by Status
# ----------------------------------------
@router.get("/status")
def filter_assets(
    status: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    assets = db.query(Asset).filter(
        Asset.status == status,
        Asset.is_deleted == False
    ).all()

    return assets


# ----------------------------------------
# Pagination
# ----------------------------------------
@router.get("/assets")
def paginated_assets(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    offset = (page - 1) * limit

    assets = (
        db.query(Asset)
        .filter(Asset.is_deleted == False)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return assets
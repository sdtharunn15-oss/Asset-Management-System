from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_admin_user
from app.models import Allocation, Asset, User
from app.schemas import (
    AllocationCreate,
    AllocationUpdate,
    AllocationResponse,
)

router = APIRouter(
    prefix="/allocations",
    tags=["Allocations"]
)



@router.post("/", response_model=AllocationResponse)
def create_allocation(
    allocation: AllocationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    
    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

   
    employee = db.query(User).filter(
        User.id == allocation.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

   
    existing_allocation = db.query(Allocation).filter(
        Allocation.asset_id == allocation.asset_id,
        Allocation.allocation_status == "Assigned"
    ).first()

    if existing_allocation:
        raise HTTPException(
            status_code=400,
            detail="Asset is already assigned"
        )

   
    new_allocation = Allocation(
        asset_id=allocation.asset_id,
        employee_id=allocation.employee_id,
        assigned_date=allocation.assigned_date,
        return_date=None,
        allocation_status="Assigned"
    )

    db.add(new_allocation)

    # Update asset status
    asset.status = "Assigned"

    db.commit()
    db.refresh(new_allocation)

    return new_allocation



@router.get("/", response_model=list[AllocationResponse])
def get_allocations(
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    return db.query(Allocation).all()


@router.get("/{allocation_id}", response_model=AllocationResponse)
def get_allocation(
    allocation_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:
        raise HTTPException(
            status_code=404,
            detail="Allocation not found"
        )

    return allocation


@router.put("/{allocation_id}", response_model=AllocationResponse)
def update_allocation(
    allocation_id: int,
    allocation_update: AllocationUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    allocation = db.query(Allocation).filter(
        Allocation.id == allocation_id
    ).first()

    if not allocation:
        raise HTTPException(
            status_code=404,
            detail="Allocation not found"
        )

    asset = db.query(Asset).filter(
        Asset.id == allocation.asset_id
    ).first()

    allocation.allocation_status = allocation_update.allocation_status
    allocation.return_date = allocation_update.return_date

    if allocation_update.allocation_status == "Returned":
        asset.status = "Available"

    elif allocation_update.allocation_status == "Lost":
        asset.status = "Lost"

    db.commit()
    db.refresh(allocation)

    return allocation
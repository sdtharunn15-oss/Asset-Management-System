from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import AssetCreate, AssetUpdate, AssetResponse
from app.database import get_db
from app.models import Asset
from app.schemas import AssetCreate, AssetResponse
from app.dependencies import get_admin_user

router = APIRouter(
    prefix="/assets",
    tags=["Assets"]
)


@router.post("/", response_model=AssetResponse)
def create_asset(
    asset: AssetCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):

    existing_asset = db.query(Asset).filter(
        Asset.asset_tag == asset.asset_tag
    ).first()

    if existing_asset:
        raise HTTPException(
            status_code=400,
            detail="Asset tag already exists"
        )

    new_asset = Asset(
        asset_name=asset.asset_name,
        asset_type=asset.asset_type,
        asset_tag=asset.asset_tag,
        purchase_date=asset.purchase_date,
        status=asset.status
    )

    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)

    return new_asset


@router.get("/", response_model=list[AssetResponse])
def get_assets(
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    return db.query(Asset).filter(
        Asset.is_deleted == False
    ).all()

@router.get("/{asset_id}", response_model=AssetResponse)
def get_asset(
    asset_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    return asset

@router.put("/{asset_id}", response_model=AssetResponse)
def update_asset(
    asset_id: int,
    updated_asset: AssetUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    for key, value in updated_asset.model_dump(exclude_unset=True).items():
        setattr(asset, key, value)

    db.commit()
    db.refresh(asset)

    return asset

@router.delete("/{asset_id}")
def delete_asset(
    asset_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_admin_user)
):
    asset = db.query(Asset).filter(
        Asset.id == asset_id,
        Asset.is_deleted == False
    ).first()

    if not asset:
        raise HTTPException(
            status_code=404,
            detail="Asset not found"
        )

    asset.is_deleted = True

    db.commit()

    return {"message": "Asset deleted successfully"}
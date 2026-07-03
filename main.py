from fastapi import FastAPI
from app.reports import router as report_router
from app.database import Base, engine
from app import models
from app.auth import router as auth_router
from app.assets import router as asset_router
from app.allocations import router as allocation_router
app = FastAPI(title="Asset Management System")

Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(asset_router)
app.include_router(allocation_router)
app.include_router(report_router)

@app.get("/")
def root():
    return {
        "message": "Asset Management System API is running!"
    }
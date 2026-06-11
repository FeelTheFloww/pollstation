from fastapi import APIRouter
from database import SessionLocal
from services import stats_service

router = APIRouter(tags=["stats"])


@router.get("/stats")
def get_stats():
    db = SessionLocal()
    try:
        return stats_service.get_stats(db)
    finally:
        db.close()
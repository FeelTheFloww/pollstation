from fastapi import APIRouter, HTTPException, Path, Query
from database import SessionLocal
from services import poll_service, result_service
from schemas.poll_schema import PollCreate, PollResponse, PollDetailResponse
from typing import Optional, Literal

router = APIRouter(prefix="/polls", tags=["polls"])


@router.post("", response_model=PollResponse, status_code=201, summary="Créer un sondage")
def create_poll(data: PollCreate):
    db = SessionLocal()
    try:
        return poll_service.create_poll(db, data.question, data.options, data.closes_at)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        db.close()


@router.get("", response_model=list[PollResponse], summary="Lister les sondages")
def get_polls(status: Optional[Literal["open", "closed"]] = Query(default=None, description="Filtre par statut")):
    db = SessionLocal()
    try:
        return poll_service.get_polls(db, status)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        db.close()


@router.get("/{poll_id}", response_model=PollDetailResponse, summary="Détail d'un sondage")
def get_poll(poll_id: int = Path(description="Identifiant du poll")):
    db = SessionLocal()
    try:
        return poll_service.get_poll_by_id(db, poll_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    finally:
        db.close()


@router.get("/{poll_id}/results", summary="Résultats d'un sondage")
def get_results(poll_id: int = Path(description="Identifiant du poll")):
    db = SessionLocal()
    try:
        return result_service.get_results(db, poll_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    finally:
        db.close()


@router.delete("/{poll_id}", status_code=204, summary="Supprimer un sondage")
def delete_poll(poll_id: int = Path(description="Identifiant du poll")):
    db = SessionLocal()
    try:
        poll_service.delete_poll(db, poll_id)
        return None
    except ValueError as e:
        msg = str(e)
        if "introuvable" in msg:
            raise HTTPException(status_code=404, detail=msg)
        else:
            raise HTTPException(status_code=409, detail=msg)
    finally:
        db.close()

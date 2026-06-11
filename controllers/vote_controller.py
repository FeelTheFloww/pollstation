from fastapi import APIRouter, HTTPException, Path
from database import SessionLocal
from services import vote_service
from schemas.vote_schema import VoteCreate, VoteResponse

router = APIRouter(tags=["votes"])


@router.post(
    "/polls/{poll_id}/vote",
    response_model=VoteResponse,
    status_code=201,
    summary="Voter pour une option",
    description="Pour connaître les `option_id` disponibles, consultez d'abord `GET /polls/{poll_id}`."
)
def vote(poll_id: int = Path(description="Identifiant du poll"), data: VoteCreate = ...):
    db = SessionLocal()
    try:
        return vote_service.vote(db, poll_id, data.option_id, data.voter_token)
    except ValueError as e:
        msg = str(e)
        if "introuvable" in msg:
            raise HTTPException(status_code=404, detail=msg)
        elif "déjà utilisé" in msg or "fermé" in msg:
            raise HTTPException(status_code=409, detail=msg)
        else:
            raise HTTPException(status_code=400, detail=msg)
    finally:
        db.close()

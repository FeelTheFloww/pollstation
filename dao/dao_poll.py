from sqlalchemy.orm import Session, joinedload
from models.Poll import Poll


def get_all(db: Session):
    return db.query(Poll).all()


def get_by_id(db: Session, poll_id: int):
    return db.query(Poll).options(joinedload(Poll.options)).filter(Poll.id == poll_id).first()
    

def create(db: Session, question: str, status: str, closes_at):
    poll = Poll(question=question,status=status,closes_at=closes_at)
    db.add(poll)
    db.commit()
    db.refresh(poll)
    return poll
  

def update(db:Session, poll_id: int, question=None,status=None, closes_at=None):
    poll = db.query(Poll).filter(Poll.id == poll_id).first()
    if not poll:
        return None
    if question is not None:
        poll.question = question
    if status is not None:
        poll.status = status
    if closes_at is not None:
        poll.closes_at = closes_at

    db.commit()
    db.refresh(poll)
    return poll


def delete(db:Session, poll_id: int):
    poll = db.query(Poll).filter(Poll.id == poll_id).first()

    if not poll:
        return None

    db.delete(poll)
    db.commit()
    return poll


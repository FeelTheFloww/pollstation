from sqlalchemy.orm import Session
from models.Vote import Vote


def get_all(db:Session):
    return db.query(Vote).all()


def get_by_id(db:Session, vote_id: int):
    return db.query(Vote).filter(Vote.id == vote_id).first()
    
def get_by_token(db: Session, poll_id: int, voter_token: str):
    return db.query(Vote).filter(
        Vote.poll_id == poll_id,
        Vote.voter_token == voter_token
    ).first()

def create(db: Session, poll_id: int, option_id: int, voter_token: str):
    vote = Vote( poll_id=poll_id,option_id=option_id,voter_token=voter_token)
    db.add(vote)
    db.commit()
    db.refresh(vote)
    return vote
  

def update(db:Session, vote_id: int, poll_id=None, option_id=None, voter_token=None):
    vote = db.query(Vote).filter(Vote.id == vote_id).first()
    if not vote:
        return None
    if poll_id is not None:
        vote.poll_id = poll_id
    if option_id is not None:
        vote.option_id = option_id
    if voter_token is not None:
        vote.voter_token = voter_token

    db.commit()
    db.refresh(vote)
    return vote


def delete(db:Session, vote_id: int):
    vote = db.query(Vote).filter(Vote.id == vote_id).first()

    if not vote:
        return None

    db.delete(vote)
    db.commit()
    return vote


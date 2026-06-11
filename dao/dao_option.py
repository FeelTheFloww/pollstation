from sqlalchemy.orm import Session
from models.Option import Option


def get_all(db:Session):
    return db.query(Option).all()


def get_by_id(db:Session, option_id: int):
    return db.query(Option).filter(Option.id == option_id).first()
    

def create(db: Session, text: str, poll_id: int):
    option = Option(text=text, poll_id=poll_id)
    db.add(option)
    db.commit()
    db.refresh(option)
    return option
  

def update(db:Session, option_id: int, text=None):
    option = db.query(Option).filter(Option.id == option_id).first()
    if not option:
        return None
    if text is not None:
        option.text = text

    db.commit()
    db.refresh(option)
    return option


def delete(db:Session, option_id: int):
    option = db.query(Option).filter(Option.id == option_id).first()

    if not option:
        return None

    db.delete(option)
    db.commit()
    return option

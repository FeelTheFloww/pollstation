from datetime import datetime, timezone
from dao import dao_poll, dao_option, dao_vote


def create_poll(db, question: str, options: list[str], closes_at=None):
    if not question or question.strip() == "":
        raise ValueError("Sondage Invalide: la question ne peut pas être vide")
    if not options or len(options) < 2:
        raise ValueError("Sondage Invalide: un sondage doit avoir au moins 2 options")
    for opt in options:
        if not opt or opt.strip() == "":
            raise ValueError("Sondage Invalide: les options ne peuvent pas être vides")
    if closes_at:
        closes_at_utc = closes_at.replace(tzinfo=timezone.utc) if closes_at.tzinfo is None else closes_at
        if closes_at_utc < datetime.now(timezone.utc):
            raise ValueError("Sondage Invalide: la date de clôture ne peut pas être dans le passé")
    poll = dao_poll.create(db, question, "open", closes_at)
    for opt in options:
        dao_option.create(db, opt, poll.id)
    return poll

def get_polls(db, status=None):
    polls = dao_poll.get_all(db)
    if status:
        if status not in ["open", "closed"]:
            raise ValueError("Filtre de statut invalide")
        polls = [p for p in polls if p.status == status]
    return polls

def get_poll_by_id(db, poll_id: int):
    poll = dao_poll.get_by_id(db, poll_id)
    if not poll:
        raise ValueError(f"Sondage {poll_id} introuvable")
    return poll

def delete_poll(db, poll_id: int):
    poll = dao_poll.get_by_id(db, poll_id)
    if not poll:
        raise ValueError(f"Sondage {poll_id} introuvable")
    votes = dao_vote.get_all(db)
    for v in votes:
        if v.poll_id == poll_id:
            raise ValueError(f"Sondage {poll_id} a des votes et ne peut pas être supprimé")

    return dao_poll.delete(db, poll_id)

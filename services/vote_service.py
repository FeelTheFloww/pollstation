from dao import dao_poll, dao_option, dao_vote


def vote(db, poll_id: int, option_id: int, voter_token: str):
    
    poll = dao_poll.get_by_id(db, poll_id)
    if not poll:
        raise ValueError(f"Sondage {poll_id} introuvable")

    if poll.status == "closed":
        raise ValueError(f"Sondage {poll_id} est fermé")

    option = dao_option.get_by_id(db, option_id)
    if not option:
        raise ValueError(f"Option {option_id} introuvable")

    if option.poll_id != poll_id:
        raise ValueError(f"Option {option_id} n'appartient pas au sondage {poll_id}")

    existing_vote = dao_vote.get_by_token(db, poll_id, voter_token)
    if existing_vote:
        raise ValueError(f"Token {voter_token} déjà utilisé pour le sondage {poll_id}")

    return dao_vote.create(db, poll_id, option_id, voter_token)
from dao import dao_poll, dao_vote


def get_results(db, poll_id: int):

    poll = dao_poll.get_by_id(db, poll_id)
    if not poll:
        raise ValueError(f"Sondage {poll_id} introuvable")

    options = poll.options

    votes = dao_vote.get_all(db)

    total_votes = 0
    vote_count = {opt.id: 0 for opt in options}

    for v in votes:
        if v.poll_id == poll_id:
            total_votes += 1
            vote_count[v.option_id] += 1

    results = []

    for opt in options:
        count = vote_count[opt.id]

        percent = (count / total_votes * 100) if total_votes > 0 else 0

        results.append({
            "id": opt.id,
            "text": opt.text,
            "votes": count,
            "percent": percent
        })

    return {
        "poll_id": poll_id,
        "total": total_votes,
        "options": results
    }
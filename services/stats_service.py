from dao import dao_poll, dao_vote


def get_stats(db):

    polls = dao_poll.get_all(db)
    votes = dao_vote.get_all(db)

    total_polls = len(polls)
    total_votes = len(votes)

    poll_vote_count = {}

    for v in votes:
        poll_vote_count[v.poll_id] = poll_vote_count.get(v.poll_id, 0) + 1

    top_poll = None

    if poll_vote_count:
        best_poll_id = max(poll_vote_count, key=poll_vote_count.get)

        best_poll = dao_poll.get_by_id(db, best_poll_id)

        if best_poll:
            top_poll = {
                "id": best_poll.id,
                "question": best_poll.question
            }

    return {
        "polls": total_polls,
        "votes": total_votes,
        "top_poll": top_poll
    }

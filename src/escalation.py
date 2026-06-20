def should_escalate(query, docs):

    query = query.lower()

    escalation_keywords = [
        "billing",
        "refund",
        "legal",
        "lawsuit",
        "account hacked",
        "payment issue"
    ]

    if len(docs) == 0:
        return True

    for word in escalation_keywords:
        if word in query:
            return True

    return False
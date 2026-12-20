def determine_solvability(
    is_complete,
    requires_technical_team,
    solution_available,
    retrieval_confidence
):
    if not is_complete:
        return {
            "value": False,
            "confidence": 0.95,
            "reason": "Ticket information is incomplete."
        }

    if requires_technical_team:
        return {
            "value": False,
            "confidence": 0.90,
            "reason": "The issue requires technical team intervention."
        }

    if not solution_available:
        return {
            "value": False,
            "confidence": 0.85,
            "reason": "No reliable solution was identified."
        }

    if retrieval_confidence < 0.4:
        return {
            "value": False,
            "confidence": 0.90,
            "reason": "Retrieved information is insufficient."
        }

    return {
        "value": True,
        "confidence": retrieval_confidence,
        "reason": "A relevant documented solution is available."
    }
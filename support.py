# support.py

def claim_supported(claim: str, context: list[str]) -> bool:
    """
    A claim is supported if it appears verbatim
    or near-verbatim in context.
    """
    claim_lower = claim.lower()
    for chunk in context:
        if claim_lower in chunk.lower():
            return True
    return False
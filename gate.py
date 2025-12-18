from claims import extract_claims
import re

def normalize(text: str) -> set[str]:
    """
    Lowercase, remove punctuation, split into tokens.
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    return set(text.split())

def claim_supported(claim: str, context: list[str]) -> bool:
    claim_tokens = normalize(claim)

    for chunk in context:
        chunk_tokens = normalize(chunk)

        # Require most of the claim tokens to appear
        overlap = claim_tokens & chunk_tokens

        if len(overlap) / max(len(claim_tokens), 1) >= 0.6:
            return True

    return False
    

def answer_is_allowed(answer: str, context: list[str]) -> bool:
    claims = extract_claims(answer)

    if not claims:
        return False

    for claim in claims:
        if not claim_supported(claim, context):
            return False

    return True
def extract_claims(answer: str) -> list[str]:
    """
    Split answer into atomic factual claims.
    For now: split by sentences.
    """
    claims = []
    for sentence in answer.split("."):
        s = sentence.strip()
        if s:
            claims.append(s)
    return claims
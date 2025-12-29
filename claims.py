def extract_claims(answer: str) -> list[str]:
    if not answer:
        return []

    separators = [" and ", " but ", " while ", " however "]
    claims = [answer.strip().rstrip(".")]

    for sep in separators:
        new_claims = []
        for c in claims:
            if sep in c:
                parts = c.split(sep)
                new_claims.extend(parts)
            else:
                new_claims.append(c)
        claims = new_claims

    return [c.strip().rstrip(".") for c in claims if c.strip()]
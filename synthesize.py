# synthesize.py

from claims import extract_claims
from support import claim_supported
from entailment import entails


def synthesize_answer(answer: str, context: list[str]) -> str:
    """
    Strict synthesis policy:
    - Every claim must be supported by context
    - One unsupported claim poisons the whole answer
    """

    claims = extract_claims(answer)

    # Safety: no claims → no answer
    if not claims:
        return "I don't know"

    for claim in claims:
        explicit_support = claim_supported(claim, context)
        semantic_support = entails(claim, context)

        if not (explicit_support or semantic_support):
            return "I don't know"

    # All claims passed
    return answer
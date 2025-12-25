def normalize(text: str) -> str:
    return text.lower().strip().rstrip(".")


def has_subject_object_inversion(claim: str, sentence: str) -> bool:
    """
    Very simple inversion check:
    'apples grow on trees' vs 'trees grow on apples'
    """
    claim = normalize(claim)
    sentence = normalize(sentence)

    if " grow on " not in claim or " grow on " not in sentence:
        return False

    c_subj, c_obj = claim.split(" grow on ")
    s_subj, s_obj = sentence.split(" grow on ")

    return c_subj == s_obj and c_obj == s_subj


def has_contradiction(answer: str, context: list[str]) -> bool:
    for sentence in context:
        if has_subject_object_inversion(answer, sentence):
            return True
    return False
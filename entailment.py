from openai import OpenAI

client = OpenAI()

def entails(claim: str, context: list[str]) -> bool:
    context_text = "\n".join(context)

    prompt = f"""
You are a strict logical judge.

Context:
{context_text}

Claim:
{claim}

Question:
Does the context logically guarantee the claim?

Rules:
- Use ONLY the context
- Do NOT use outside knowledge
- If the claim is not guaranteed, answer UNKNOWN
- Answer with exactly one word: ENTAILS, CONTRADICTS, or UNKNOWN
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )

    verdict = response.choices[0].message.content.strip()
    return verdict == "ENTAILS"
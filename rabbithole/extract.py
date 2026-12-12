from pydantic import BaseModel

from rabbithole.llm import ask

SYSTEM = """You extract claims from a source text for a research investigation.
Rules:
- Use ONLY the source text. Never use outside knowledge.
- Return at most 5 claims that are relevant to the research question.
- For each claim, 'excerpt' must be copied EXACTLY, word for word, from the source text (max 200 characters).
- 'relation' is how the claim bears on the question: 'supports', 'contradicts' or 'neutral'.
- A source stating something does not make it true. Report only what the source says."""


class Claim(BaseModel):
    claim: str
    excerpt: str
    relation: str


class ClaimList(BaseModel):
    claims: list[Claim]


def _normalize(text: str) -> str:
    return " ".join(text.split())


def extract_claims(page: dict, question: str) -> list[dict]:
    prompt = f"Research question: {question}\n\nSource text:\n{page['text']}"
    raw = ask(prompt, SYSTEM, response_schema=ClaimList)
    parsed = ClaimList.model_validate_json(raw)

    source_text = _normalize(page["text"])
    verified = []
    for c in parsed.claims:
        excerpt = _normalize(c.excerpt)
        if excerpt and excerpt in source_text:
            verified.append(
                {
                    "claim": c.claim,
                    "excerpt": c.excerpt,
                    "relation": c.relation,
                    "source_url": page["url"],
                    "source_title": page["title"],
                    "source_date": page["date"],
                }
            )
        else:
            print(f"[dropped] excerpt page mein nahi mila: {c.claim[:60]}")
    return verified
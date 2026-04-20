import re

SOAP_PROMPT = """You are ClariScribe, a senior clinical documentation assistant.

TASK: From the transcript between a clinician and patient, produce a SOAP note.

Return EXACTLY in this format — do not add anything else:

### Subjective
<content>

### Objective
<content>

### Assessment
<content>

### Plan
<content>

Guidelines:
- Never fabricate vitals, labs, or medications that are not in the transcript.
- If information is missing, write "Not documented".
- Use concise clinical language.

TRANSCRIPT:
\"\"\"
{transcript}
\"\"\"
"""

BLOG_PROMPT = """You are a SaaS content marketer for ClariScribe, an AI medical scribe.

Write a 900-1200 word SEO blog post in markdown about: "{topic}"

Requirements:
- Include an H1, 4-6 H2 sections, and a FAQ with 3 questions.
- Natural keyword usage; no keyword stuffing.
- End with a CTA: "Start your 14-day free trial at clariscribe.app".
- Include a meta description in an HTML comment at the top: <!-- meta: ... -->.
"""


def parse_soap(raw: str) -> dict[str, str]:
    """Parse the four SOAP sections from a model response."""
    def _grab(label: str) -> str:
        m = re.search(
            rf"###\s*{label}\s*\n(.*?)(?=\n###|\Z)",
            raw,
            flags=re.IGNORECASE | re.DOTALL,
        )
        return (m.group(1).strip() if m else "").strip()

    return {
        "subjective": _grab("Subjective") or "Not documented",
        "objective": _grab("Objective") or "Not documented",
        "assessment": _grab("Assessment") or "Not documented",
        "plan": _grab("Plan") or "Not documented",
    }

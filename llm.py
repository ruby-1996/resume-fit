import json
import anthropic
from prompt import SYSTEM_PROMPT, build_user_message

_client = anthropic.Anthropic()


def analyze(resume: str, jd: str) -> dict:
    response = _client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=[{
            "type": "text",
            "text": SYSTEM_PROMPT,
            "cache_control": {"type": "ephemeral"},
        }],
        messages=[{
            "role": "user",
            "content": build_user_message(resume, jd),
        }],
    )
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)

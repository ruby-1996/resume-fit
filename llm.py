import json
from collections.abc import Callable

import anthropic
from prompt import SYSTEM_PROMPT, build_user_message

_client = anthropic.Anthropic()


def analyze(resume: str, jd: str, on_progress: Callable[[int], None] | None = None) -> dict:
    """Stream the analysis to keep the connection alive during long API calls.

    on_progress(chars_received) is called after each streamed chunk so callers
    can update a progress indicator without waiting for the full response.
    """
    with _client.messages.stream(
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
    ) as stream:
        chunks = []
        for text_chunk in stream.text_stream:
            chunks.append(text_chunk)
            if on_progress:
                on_progress(sum(len(c) for c in chunks))

    text = "".join(chunks).strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0].strip()
    return json.loads(text)

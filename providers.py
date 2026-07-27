"""Provider adapters for the eval harness.

Each adapter takes (model, prompt, effort, max_tokens) and returns a
normalized dict so runs are comparable across providers:

    {
      "output_text":     str,          # the answer text
      "reasoning_text":  str,          # thinking summary / reasoning (may be "")
      "usage":           {"input_tokens", "output_tokens", "reasoning_tokens"},
      "raw_usage":       dict,         # provider-specific usage, untouched
      "raw_content":     list | dict,  # provider-specific response payload
      "stop_reason":     str,
      "response_model":  str,
      "request_id":      str | None,
      "refused":         bool,
    }

Effort is expressed on the Anthropic scale (low/medium/high/xhigh/max) and
mapped per provider — mappings are approximate, see each adapter.

Auth: Anthropic via ANTHROPIC_API_KEY or an `ant auth login` profile;
OpenAI via OPENAI_API_KEY; Gemini via GEMINI_API_KEY or GOOGLE_API_KEY.
"""
from __future__ import annotations


def call_anthropic(model: str, prompt: str, effort: str, max_tokens: int) -> dict:
    import anthropic

    if effort == "minimal":
        raise ValueError("effort 'minimal' is Gemini-only; the Anthropic scale "
                         "bottoms out at 'low'")

    client = anthropic.Anthropic()
    with client.messages.stream(
        model=model,
        max_tokens=max_tokens,
        thinking={"type": "adaptive", "display": "summarized"},
        output_config={"effort": effort},
        messages=[{"role": "user", "content": prompt}],
    ) as stream:
        msg = stream.get_final_message()

    usage = msg.usage.model_dump()
    return {
        "output_text": "".join(b.text for b in msg.content if b.type == "text"),
        "reasoning_text": "".join(
            b.thinking for b in msg.content if b.type == "thinking"),
        "usage": {"input_tokens": usage.get("input_tokens"),
                  "output_tokens": usage.get("output_tokens"),
                  "reasoning_tokens": None},  # not reported separately
        "raw_usage": usage,
        "raw_content": [b.model_dump() for b in msg.content],
        "stop_reason": msg.stop_reason,
        "response_model": msg.model,
        "request_id": msg._request_id,
        "refused": msg.stop_reason == "refusal",
    }


def call_openai(model: str, prompt: str, effort: str, max_tokens: int) -> dict:
    from openai import OpenAI

    if effort == "minimal":
        raise ValueError("effort 'minimal' is Gemini-only; OpenAI reasoning "
                         "effort bottoms out at 'low'")
    # OpenAI reasoning effort tops out at "high"
    effort_map = {"low": "low", "medium": "medium",
                  "high": "high", "xhigh": "high", "max": "high"}
    client = OpenAI()
    resp = client.responses.create(
        model=model,
        input=prompt,
        reasoning={"effort": effort_map[effort], "summary": "auto"},
        max_output_tokens=max_tokens,
    )

    reasoning_parts = []
    for item in resp.output or []:
        if item.type == "reasoning":
            for s in getattr(item, "summary", []) or []:
                reasoning_parts.append(getattr(s, "text", ""))
    usage = resp.usage.model_dump() if resp.usage else {}
    details = usage.get("output_tokens_details") or {}
    return {
        "output_text": resp.output_text or "",
        "reasoning_text": "\n".join(reasoning_parts),
        "usage": {"input_tokens": usage.get("input_tokens"),
                  "output_tokens": usage.get("output_tokens"),
                  "reasoning_tokens": details.get("reasoning_tokens")},
        "raw_usage": usage,
        "raw_content": resp.model_dump().get("output", []),
        "stop_reason": (resp.incomplete_details.reason
                        if resp.incomplete_details else resp.status),
        "response_model": resp.model,
        "request_id": getattr(resp, "_request_id", None),
        "refused": resp.status == "failed",
    }


def call_gemini(model: str, prompt: str, effort: str, max_tokens: int) -> dict:
    from google import genai
    from google.genai import types

    # Gemini 3+ takes semantic thinking_level; thinking_budget is legacy there
    # and documented as giving suboptimal results (the two are mutually
    # exclusive — sending both is a 400). Gemini 2.5 and older only know
    # thinking_budget, so the family decides which knob we set.
    # "minimal" is a Gemini-only floor (near-zero thinking) with no equivalent on
    # the Anthropic scale; the other adapters reject it rather than silently
    # substituting their own floor, which would make a sweep incomparable.
    level_map = {"minimal": "MINIMAL", "low": "LOW", "medium": "MEDIUM",
                 "high": "HIGH", "xhigh": "HIGH", "max": "HIGH"}  # HIGH is the ceiling
    budget_map = {"minimal": 0, "low": 2048, "medium": 8192, "high": 16384,
                  "xhigh": 24576, "max": -1}      # -1 = dynamic (model decides)

    if model.startswith("gemini-3"):
        thinking = types.ThinkingConfig(include_thoughts=True,
                                        thinking_level=level_map[effort])
        sent = {"thinking_level": level_map[effort]}
    else:
        thinking = types.ThinkingConfig(include_thoughts=True,
                                        thinking_budget=budget_map[effort])
        sent = {"thinking_budget": budget_map[effort]}

    client = genai.Client()
    resp = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types.GenerateContentConfig(
            max_output_tokens=max_tokens,
            thinking_config=thinking,
        ),
    )

    output, reasoning = [], []
    cand = resp.candidates[0] if resp.candidates else None
    for part in (cand.content.parts if cand and cand.content else []) or []:
        if not getattr(part, "text", None):
            continue
        (reasoning if getattr(part, "thought", False) else output).append(part.text)
    um = resp.usage_metadata
    return {
        "thinking_param": sent,  # which knob this family actually accepts
        "output_text": "".join(output),
        "reasoning_text": "".join(reasoning),
        "usage": {"input_tokens": um.prompt_token_count if um else None,
                  "output_tokens": um.candidates_token_count if um else None,
                  "reasoning_tokens": um.thoughts_token_count if um else None},
        "raw_usage": um.model_dump() if um else {},
        "raw_content": resp.model_dump().get("candidates", []),
        "stop_reason": str(cand.finish_reason) if cand else "no_candidate",
        "response_model": getattr(resp, "model_version", model),
        "request_id": getattr(resp, "response_id", None),
        "refused": bool(cand and str(cand.finish_reason) in
                        ("FinishReason.SAFETY", "FinishReason.PROHIBITED_CONTENT")),
    }


PROVIDERS = {"anthropic": call_anthropic, "openai": call_openai,
             "gemini": call_gemini}


def infer_provider(model: str) -> str:
    m = model.lower()
    if m.startswith("claude"):
        return "anthropic"
    if m.startswith(("gpt", "o1", "o3", "o4")):
        return "openai"
    if m.startswith("gemini"):
        return "gemini"
    raise ValueError(f"cannot infer provider from model {model!r}; "
                     f"pass --provider explicitly")

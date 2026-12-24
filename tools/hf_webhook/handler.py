"""Pure-Python handler for Hugging Face webhook payloads (no network, no server).

Docs: https://huggingface.co/docs/hub/webhooks
HF sends the secret you configured in the `X-Webhook-Secret` header.
"""
import hmac

PUBLIC_ACTIONS = {"create", "update", "delete", "move"}


def verify_secret(header_value, expected):
    """Constant-time check of the X-Webhook-Secret header."""
    if not header_value or not expected:
        return False
    return hmac.compare_digest(header_value, expected)


def broad_scope(scope):
    """Unknown narrower scopes count as 'update' on the broader scope (per docs)."""
    known = ("repo.content", "repo.config", "repo", "discussion.comment", "discussion")
    for k in known:
        if scope == k or scope.startswith(k + "."):
            return k
    return scope


def summarize(payload):
    """Return a one-line summary, or None if the payload is malformed."""
    try:
        ev = payload["event"]
        repo = payload["repo"]
        scope, action = broad_scope(ev["scope"]), ev["action"]
        line = f'{repo["type"]} {repo["name"]}: {scope}/{action}'
    except (KeyError, TypeError):
        return None
    refs = payload.get("updatedRefs") or []
    if refs:
        line += " refs=" + ",".join(r["ref"] for r in refs)
    d = payload.get("discussion")
    if d:
        kind = "PR" if d.get("isPullRequest") else "discussion"
        line += f' {kind} #{d.get("num")}'
    return line

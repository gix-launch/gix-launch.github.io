"""Read assignments from the live Canvas course (read-only GET requests).

Needs CANVAS_API_TOKEN, and optionally CANVAS_BASE_URL, in the environment or in the git-ignored .env file.
See .env.example.
"""
import html
import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE_URL = "https://canvas.uw.edu"
TIMEOUT_SECONDS = 30


class CanvasError(RuntimeError):
    """A problem reading Canvas, with a message that is safe to print."""


def parse_env(text: str) -> dict[str, str]:
    pairs = (line.split("=", 1) for line in text.splitlines() if "=" in line and not line.lstrip().startswith("#"))
    return {k.strip(): v.strip().strip("\"'") for k, v in pairs}


def load_config(env_path: str = ".env") -> tuple[str, str]:
    """Return (base_url, token); real environment variables win over the .env file."""
    file_values = {}
    if os.path.isfile(env_path):
        with open(env_path, encoding="utf-8") as f:
            file_values = parse_env(f.read())
    values = {**file_values, **os.environ}
    token = values.get("CANVAS_API_TOKEN", "")
    base_url = values.get("CANVAS_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    if not token:
        raise CanvasError("CANVAS_API_TOKEN is not set. Copy .env.example to .env and paste your Canvas token.")
    if not base_url.startswith("https://"):
        raise CanvasError("CANVAS_BASE_URL must start with https://")
    return base_url, token


def fetch_groups(course_id: int) -> list[dict]:
    """Assignment groups, each with its assignments."""
    base_url, token = load_config()
    url = f"{base_url}/api/v1/courses/{course_id}/assignment_groups?per_page=100&include[]=assignments"
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
            return json.load(response)
    except urllib.error.HTTPError as e:
        hint = " The token may have expired or been revoked." if e.code == 401 else ""
        raise CanvasError(f"Canvas returned HTTP {e.code} for course {course_id}.{hint}") from e
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        raise CanvasError(f"Could not read course {course_id} from Canvas: {e}") from e


def to_rubric(criteria: list[dict] | None) -> dict | None:
    if not criteria:
        return None
    return {"bands": "", "criteria": [{
        "name": (c.get("description") or "").strip(),
        "points": float(c.get("points") or 0),
        "description": (c.get("long_description") or "").strip(),
        "levels": [{"label": (r.get("description") or "").strip(), "points": float(r.get("points") or 0),
                    "text": (r.get("long_description") or "").strip()} for r in c.get("ratings") or []],
    } for c in criteria]}


def to_records(groups: list[dict]) -> list[dict]:
    """Flatten API groups into the records import_canvas.py works with."""
    return [{
        "group": html.unescape(g["name"]).strip(),
        "title": a["name"],
        "published": bool(a.get("published")),
        "due_at": (a.get("due_at") or "").removesuffix("Z"),
        "points": float(a.get("points_possible") or 0),
        "body": a.get("description") or "",
        "rubric": to_rubric(a.get("rubric")),
    } for g in groups for a in g.get("assignments") or []]

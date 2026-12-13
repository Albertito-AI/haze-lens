"""Keep three clocks distinct when reconstructing a Haze Lens episode."""

from datetime import datetime
import re

DESCRIPTION = (
    "Compare a documented event with observation, provider update and capture times "
    "for one episode. Use ISO timestamps to seconds with Z or an offset. Omit unknown times."
)
_CLOCKS = ("observed_at", "provider_updated_at", "captured_at")
_EVENT = "event_occurred_at"
SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["observed_at", _EVENT],
    "properties": {key: {"type": "string", "maxLength": 40} for key in (*_CLOCKS, _EVENT)},
}
EXAMPLE = {
    "observed_at": "2026-01-02T08:00:00+08:00",
    "provider_updated_at": "2026-01-02T00:14:00Z",
    "captured_at": "2026-01-02T00:25:00.500Z",
    "event_occurred_at": "2026-01-02T08:20:00+08:00",
}


def _instant(value):
    pattern = (r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}"
               r"(?:\.[0-9]{1,6})?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])")
    if not re.fullmatch(pattern, value) or value.endswith("-00:00"):
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def analyse(data: dict) -> dict:
    times = {key: _instant(value) for key, value in data.items()}
    missing = [key for key in (*_CLOCKS, _EVENT) if times.get(key) is None]
    review = [f"Verify the date and UTC offset for {key}." for key in missing]
    event = times[_EVENT]
    deltas = {}
    for i, key in enumerate(_CLOCKS):
        time = times.get(key)
        if time is None:
            continue
        for earlier in _CLOCKS[:i]:
            if times.get(earlier) and time < times[earlier]:
                review.append(f"{key} precedes {earlier}. Check source versions and clock settings.")
        if event:
            deltas[key] = (event - time).total_seconds()
    return {
        "event_minus_timestamp_seconds": deltas, "review": review,
        "scope": "Negative values place the event earlier. Compare records only within one episode. "
                 "Neither provider update nor capture establishes publication, institutional knowledge, "
                 "causation or a legal deadline.",
        "next_check": "Verify the event and each clock separately against the dated source and pinpoint.",
    }

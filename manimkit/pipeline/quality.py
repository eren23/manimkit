"""Quality flag <-> resolution mapping.

Matches Manim's own conventions:
    -ql   480p15
    -qm   720p30
    -qh   1080p60
    -qk   2160p60
"""
from __future__ import annotations

QUALITY_TO_RESOLUTION: dict[str, str] = {
    "-ql": "480p15",
    "-qm": "720p30",
    "-qh": "1080p60",
    "-qk": "2160p60",
}


def resolve_quality(value: str) -> str:
    """Accept any of: `-ql`, `ql`, `l`, `low`, `480p15`. Return the canonical
    `-ql`-style flag."""
    if not value:
        return "-ql"
    v = value.lower().strip()
    aliases = {
        "-ql": "-ql", "ql": "-ql", "l": "-ql", "low": "-ql", "480p15": "-ql",
        "-qm": "-qm", "qm": "-qm", "m": "-qm", "medium": "-qm", "720p30": "-qm",
        "-qh": "-qh", "qh": "-qh", "h": "-qh", "high": "-qh", "1080p60": "-qh",
        "-qk": "-qk", "qk": "-qk", "k": "-qk", "4k": "-qk", "2160p60": "-qk",
    }
    if v in aliases:
        return aliases[v]
    raise ValueError(
        f"unknown quality flag '{value}'. "
        f"Use one of: -ql / -qm / -qh / -qk (or 'low'/'medium'/'high'/'4k')."
    )


def resolution_for(quality: str) -> str:
    """Resolution string corresponding to a canonical quality flag."""
    canonical = resolve_quality(quality)
    return QUALITY_TO_RESOLUTION[canonical]

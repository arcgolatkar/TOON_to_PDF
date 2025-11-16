from __future__ import annotations

from typing import Any


def to_toon(value: Any, indent: int = 0) -> str:
    """Serialize Python structures into TOON string form."""
    space = "  " * indent
    if isinstance(value, dict):
        lines = ["("]
        for key, val in value.items():
            lines.append(f"{space}  {key}: {to_toon(val, indent + 1)}")
        lines.append(f"{space})")
        return "\n".join(lines)

    if isinstance(value, (list, tuple)):
        items = ", ".join(to_toon(item, indent + 1) for item in value)
        return f"[ {items} ]"

    if isinstance(value, str):
        escaped = value.replace('"', '\\"')
        return f"\"{escaped}\""

    if isinstance(value, bool):
        return "true" if value else "false"

    if value is None:
        return "null"

    return str(value)


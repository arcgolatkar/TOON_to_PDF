from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterable, Sequence


@dataclass
class ResumeTheme:
    """Global layout configuration for resume pages."""

    page_size: str = "letter"
    margin_left: float = 48.0
    margin_right: float = 48.0
    margin_top: float = 54.0
    margin_bottom: float = 54.0

    heading_font_size: float = 12.0
    heading_color: tuple[float, float, float] = (0.16, 0.32, 0.52)
    heading_gap: float = 18.0

    body_font: str = "Helvetica"
    body_size: float = 10.0
    body_line_height: float = 1.35  # multiplier applied to spacing
    paragraph_gap: float = 14.0

    bullet_prefix: str = "-"
    bullet_indent: float = 12.0
    bullet_gap: float = 10.0

    divider_color: tuple[float, float, float] = (0.7, 0.7, 0.7)
    divider_width: float = 0.5
    divider_gap: float = 12.0


def _spacing(height: float, multiplier: float = 1.0) -> float:
    return height * multiplier


@dataclass
class ResumeBuilder:
    """Utility for generating TOON schemas using relative layout instructions."""

    theme: ResumeTheme = field(default_factory=ResumeTheme)
    current_y: float = field(init=False)
    schemas: list[dict[str, Any]] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        self.current_y = self.theme.margin_top

    # ---- public API -------------------------------------------------
    def add_section_title(self, text: str, *, color: tuple[float, float, float] | None = None) -> None:
        """Add a section heading at the current cursor."""
        self._append_schema(
            content={
                "type": "text",
                "text": text,
                "fontSize": self.theme.heading_font_size,
                "bold": True,
                "color": color or self.theme.heading_color,
            },
            x=self.theme.margin_left,
            y=self.current_y,
        )
        self._advance(self.theme.heading_gap)

    def add_divider(self, *, color: tuple[float, float, float] | None = None, gap: float | None = None) -> None:
        """Draw a horizontal divider spanning the content width."""
        left = self.theme.margin_left
        right = max(
            left,
            self._page_width - self.theme.margin_right,
        )
        self._append_schema(
            content={
                "type": "line",
                "strokeWidth": self.theme.divider_width,
                "color": color or self.theme.divider_color,
            },
            x=left,
            y=self.current_y,
            x2=right,
            y2=self.current_y,
        )
        self._advance(gap or self.theme.divider_gap)

    def add_paragraph(
        self,
        text: str,
        *,
        indent: float = 0.0,
        font_size: float | None = None,
        line_height: float | None = None,
        bold: bool | None = None,
    ) -> None:
        """Add a free-form paragraph."""
        content: dict[str, Any] = {
            "type": "text",
            "text": text,
            "font": self.theme.body_font,
            "fontSize": font_size or self.theme.body_size,
            "lineHeight": line_height or self.theme.body_line_height,
        }
        if bold is not None:
            content["bold"] = bold
        self._append_schema(
            content=content,
            x=self.theme.margin_left + indent,
            y=self.current_y,
        )
        self._advance(
            self.theme.paragraph_gap
            if line_height is None
            else _spacing((line_height or self.theme.body_line_height) * (font_size or self.theme.body_size), 0.8)
        )

    def add_bullet(
        self,
        text: str,
        *,
        prefix: str | None = None,
        indent: float | None = None,
    ) -> None:
        """Add a bulleted line."""
        self._append_schema(
            content={
                "type": "bullet",
                "text": text,
                "prefix": prefix or self.theme.bullet_prefix,
                "indent": indent if indent is not None else self.theme.bullet_indent,
                "font": self.theme.body_font,
                "fontSize": self.theme.body_size,
            },
            x=self.theme.margin_left,
            y=self.current_y,
        )
        self._advance(self.theme.bullet_gap)

    def add_gap(self, amount: float) -> None:
        """Advance the cursor by a fixed amount."""
        self._advance(amount)

    def build_dict(self) -> dict[str, Any]:
        """Return a pdfme/TOON-compatible dict."""
        return {
            "basePdf": self.theme.page_size,
            "schemas": self.schemas,
        }

    def build_toon(self) -> str:
        """Return the layout encoded as a TOON string."""
        return _to_toon(self.build_dict())

    # ---- internals --------------------------------------------------
    @property
    def _page_width(self) -> float:
        if isinstance(self.theme.page_size, (tuple, list)) and len(self.theme.page_size) == 2:
            return float(self.theme.page_size[0])
        # fall back to letter width in points
        return 612.0

    def _advance(self, delta: float) -> None:
        self.current_y += max(delta, 0.0)

    def _append_schema(self, *, content: dict[str, Any], x: float, y: float, x2: float | None = None, y2: float | None = None) -> None:
        position: dict[str, Any] = {"x": round(x, 3), "y": round(y, 3)}
        if x2 is not None:
            position["x2"] = round(x2, 3)
        if y2 is not None:
            position["y2"] = round(y2, 3)
        self.schemas.append({
            "content": content,
            "position": position,
        })


# ---- TOON serialization helpers -----------------------------------------

def _to_toon(value: Any, indent: int = 0) -> str:
    space = "  " * indent
    if isinstance(value, dict):
        lines = ["("]
        for key, val in value.items():
            lines.append(f"{space}  {key}: {_to_toon(val, indent + 1)}")
        lines.append(f"{space})")
        return "\n".join(lines)
    if isinstance(value, (list, tuple)):
        inner = ", ".join(_to_toon(item, indent) for item in value)
        return f"[ {inner} ]"
    if isinstance(value, str):
        escaped = value.replace('"', '\\"')
        return f"\"{escaped}\""
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    return str(value)


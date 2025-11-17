from __future__ import annotations

from dataclasses import dataclass, field
import math
from typing import Any, Iterable

from .theme import ResumeTheme
from .serializer import to_toon


@dataclass
class ResumeBuilder:
    """Stateful helper that lays out resume elements vertically."""

    theme: ResumeTheme = field(default_factory=ResumeTheme)
    current_y: float = field(init=False)
    schemas: list[dict[str, Any]] = field(default_factory=list, init=False)

    def __post_init__(self) -> None:
        self.current_y = self.theme.margin_top

    # -----------------------------
    def add_header(self, lines: Iterable[str], *, font_size: float | None = None) -> None:
        """Add stacked header lines (e.g., name and contact)."""
        lines = list(lines)
        if not lines:
            return

        name = lines[0]
        self._append_schema(
            content={
                "type": "text",
                "text": name,
                "font": self.theme.body_font,
                "fontSize": font_size or self.theme.header_name_font_size,
                "bold": True,
            },
            x=self.theme.margin_left,
            y=self.current_y,
            max_width=self.theme.content_width(),
        )
        self._advance(self.theme.heading_gap)

        contact_lines = lines[1:]
        for line in contact_lines:
            self.add_paragraph(
                line,
                font_size=self.theme.header_contact_font_size,
                line_height=self.theme.header_contact_line_height,
                bold=False,
            )

    def add_section_title(self, text: str) -> None:
        self._append_schema(
            content={
                "type": "text",
                "text": text.upper(),
                "fontSize": self.theme.heading_font_size,
                "bold": True,
                "color": self.theme.heading_color,
            },
            x=self.theme.margin_left,
            y=self.current_y,
        )
        self._advance(self.theme.heading_gap)

    def add_divider(self) -> None:
        left = self.theme.margin_left
        right = left + self.theme.content_width()
        self._append_schema(
            content={
                "type": "line",
                "strokeWidth": self.theme.divider_width,
                "color": self.theme.divider_color,
            },
            x=left,
            y=self.current_y,
            x2=right,
            y2=self.current_y,
        )
        self._advance(self.theme.divider_gap)

    def add_paragraph(
        self,
        text: str,
        *,
        indent: float = 0.0,
        font_size: float | None = None,
        line_height: float | None = None,
        bold: bool | None = None,
    ) -> None:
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
            max_width=self.theme.content_width() - indent,
        )
        lh = line_height or self.theme.body_line_height
        size = font_size or self.theme.body_size
        text_height = self._estimate_text_height(text, size, lh, indent)
        extra = max(self.theme.paragraph_gap, 2.0)
        self._advance(text_height + extra)

    def add_bullet(self, text: str, *, prefix: str | None = None, indent: float | None = None) -> None:
        indent_value = indent if indent is not None else self.theme.bullet_indent
        self._append_schema(
            content={
                "type": "bullet",
                "text": text,
                "prefix": prefix or self.theme.bullet_prefix,
                "indent": indent_value,
                "font": self.theme.body_font,
                "fontSize": self.theme.body_size,
            },
            x=self.theme.margin_left,
            y=self.current_y,
            max_width=self.theme.content_width() - indent_value,
        )
        text_height = self._estimate_text_height(
            f"{prefix or self.theme.bullet_prefix} {text}",
            self.theme.body_size,
            self.theme.body_line_height,
            indent_value,
        )
        extra = max(self.theme.bullet_gap, 1.0)
        self._advance(text_height + extra)

    def add_gap(self, amount: float) -> None:
        self._advance(amount)

    def build_dict(self) -> dict[str, Any]:
        return {
            "basePdf": self.theme.page_size,
            "schemas": self.schemas,
        }

    def build_toon(self) -> str:
        return to_toon(self.build_dict())

    # -----------------------------
    def _advance(self, delta: float) -> None:
        self.current_y += max(delta, 0.0)

    def _append_schema(
        self,
        *,
        content: dict[str, Any],
        x: float,
        y: float,
        x2: float | None = None,
        y2: float | None = None,
        max_width: float | None = None,
    ) -> None:
        position: dict[str, Any] = {"x": round(x, 3), "y": round(y, 3)}
        if x2 is not None:
            position["x2"] = round(x2, 3)
        if y2 is not None:
            position["y2"] = round(y2, 3)
        if max_width is not None:
            position["maxWidth"] = round(max_width, 3)
        self.schemas.append({"content": content, "position": position})

    def _estimate_text_height(self, text: str, font_size: float, line_height: float, indent: float = 0.0) -> float:
        width = max(self.theme.content_width() - indent, 60.0)
        chars_per_line = max(width / (font_size * 0.55), 20.0)
        length = max(len(text), 1)
        lines = max(1, math.ceil(length / chars_per_line))
        return lines * font_size * line_height


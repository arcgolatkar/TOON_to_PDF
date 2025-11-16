from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ResumeTheme:
    """Global layout configuration used by the layout engine."""

    page_size: str | tuple[float, float] = "letter"

    margin_left: float = 48.0
    margin_right: float = 48.0
    margin_top: float = 54.0
    margin_bottom: float = 54.0

    heading_font_size: float = 12.0
    heading_color: tuple[float, float, float] = (0.16, 0.32, 0.52)
    heading_gap: float = 18.0

    body_font: str = "Helvetica"
    body_size: float = 10.0
    body_line_height: float = 1.35
    paragraph_gap: float = 14.0

    bullet_prefix: str = "-"
    bullet_indent: float = 12.0
    bullet_gap: float = 10.0

    divider_color: tuple[float, float, float] = (0.7, 0.7, 0.7)
    divider_width: float = 0.6
    divider_gap: float = 12.0

    def content_width(self) -> float:
        width = 612.0
        if isinstance(self.page_size, (tuple, list)) and len(self.page_size) == 2:
            width = float(self.page_size[0])
        return width - self.margin_left - self.margin_right


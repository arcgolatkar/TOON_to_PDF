from __future__ import annotations

from pathlib import Path
from typing import Any, Iterable

from toon_to_pdf import generate_from_toon

from .layout import ResumeBuilder


def render_resume_to_toon(data: dict[str, Any], *, builder: ResumeBuilder | None = None) -> str:
    """Populate the builder with structured data and return TOON."""
    builder = builder or ResumeBuilder()

    header = data.get("header") or {}
    header_lines: list[str] = []
    if header.get("name"):
        header_lines.append(header["name"])
    if header.get("subtitle"):
        header_lines.append(header["subtitle"])
    if header.get("contact"):
        contact = " | ".join(header["contact"])
        header_lines.append(contact)
    if header_lines:
        builder.add_header(header_lines)
        builder.add_divider()

    for section in data.get("sections", []):
        builder.add_section_title(section["title"])
        for paragraph in section.get("paragraphs", []):
            builder.add_paragraph(paragraph)
        for entry in section.get("entries", []):
            if headline := entry.get("headline"):
                builder.add_paragraph(headline, bold=True)
            for bullet in entry.get("bullets", []):
                builder.add_bullet(bullet)
            builder.add_gap(4.0)

    if skills := data.get("skills"):
        builder.add_section_title("Skills")
        builder.add_paragraph(" | ".join(skills))

    return builder.build_toon()


def render_resume_to_pdf(data: dict[str, Any], output_path: str | Path, *, builder: ResumeBuilder | None = None) -> None:
    toon = render_resume_to_toon(data, builder=builder)
    generate_from_toon(toon, output_path)


from __future__ import annotations

import json
from pathlib import Path
from typing import Any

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
    contact_lines = _normalize_contact(header.get("contact"))
    if contact_lines:
        header_lines.append(" | ".join(contact_lines))
    if header_lines:
        builder.add_header(header_lines)
        builder.add_divider()

    sections = data.get("sections", [])
    for idx, section in enumerate(sections):
        if idx > 0:
            builder.add_divider()
        builder.add_section_title(section["title"])
        for paragraph in section.get("paragraphs", []):
            builder.add_paragraph(paragraph)
        for entry in section.get("entries", []):
            if headline := entry.get("headline"):
                builder.add_paragraph(headline, bold=True)
            for bullet in entry.get("bullets", []):
                builder.add_bullet(bullet)
            builder.add_gap(builder.theme.entry_gap)

    if skills := data.get("skills"):
        builder.add_divider()
        builder.add_section_title("Skills")
        builder.add_paragraph(" | ".join(skills))

    return builder.build_toon()


def render_resume_to_pdf(data: dict[str, Any], output_path: str | Path, *, builder: ResumeBuilder | None = None) -> None:
    toon = render_resume_to_toon(data, builder=builder)
    generate_from_toon(toon, output_path)


def render_resume_file_to_pdf(input_path: str | Path, output_path: str | Path, *, builder: ResumeBuilder | None = None) -> None:
    """Render a resume from either JSON or TOON file."""
    input_path = Path(input_path)
    text = input_path.read_text()

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        # treat as TOON
        generate_from_toon(text, output_path)
        return

    render_resume_to_pdf(data, output_path, builder=builder)


def _normalize_contact(contact: Any) -> list[str]:
    if contact is None:
        return []
    if isinstance(contact, dict):
        return [str(value) for value in contact.values() if value]
    if isinstance(contact, (list, tuple)):
        return [str(value) for value in contact if value]
    return [str(contact)]


from __future__ import annotations

import argparse
from pathlib import Path

from .renderer import render_resume_file_to_pdf


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Render JSON resume into PDF.")
    parser.add_argument("input", type=Path, help="Path to JSON file produced by the LLM.")
    parser.add_argument("output", type=Path, help="Destination PDF path.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    render_resume_file_to_pdf(args.input, args.output)


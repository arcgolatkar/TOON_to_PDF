from __future__ import annotations

import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

fake_module = types.ModuleType("toon_to_pdf")
fake_module.generate_from_toon = lambda *args, **kwargs: None
sys.modules.setdefault("toon_to_pdf", fake_module)

from builder.renderer import render_resume_file_to_pdf


class RendererTests(unittest.TestCase):
    def test_render_resume_file_detects_json(self):
        tmp_path = Path(self._get_tmp_dir())
        input_path = tmp_path / "resume.json"
        input_path.write_text('{"sections": []}')
        output_path = tmp_path / "resume.pdf"

        with patch("builder.renderer.render_resume_to_pdf") as mock_render:
            render_resume_file_to_pdf(input_path, output_path)
            mock_render.assert_called_once()

    def test_render_resume_file_detects_toon(self):
        tmp_path = Path(self._get_tmp_dir())
        input_path = tmp_path / "resume.toon"
        input_path.write_text('( basePdf: "blank" )')
        output_path = tmp_path / "resume.pdf"

        with patch("builder.renderer.generate_from_toon") as mock_generate:
            render_resume_file_to_pdf(input_path, output_path)
            mock_generate.assert_called_once()

    def _get_tmp_dir(self) -> str:
        import tempfile

        return tempfile.mkdtemp()


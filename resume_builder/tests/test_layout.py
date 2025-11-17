import unittest

from builder.layout import ResumeBuilder
from builder.theme import ResumeTheme


class ResumeLayoutTests(unittest.TestCase):
    def test_builder_tracks_cursor_and_emits_schemas(self):
        theme = ResumeTheme(margin_left=40, margin_top=60)
        builder = ResumeBuilder(theme)

        builder.add_section_title("Summary")
        builder.add_paragraph("Example paragraph")
        builder.add_bullet("Example bullet")
        builder.add_divider()

        doc = builder.build_dict()

        self.assertEqual(doc["basePdf"], "letter")
        self.assertEqual(len(doc["schemas"]), 4)
        self.assertEqual(doc["schemas"][0]["content"]["text"], "SUMMARY")
        self.assertEqual(doc["schemas"][2]["content"]["type"], "bullet")


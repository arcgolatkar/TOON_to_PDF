import unittest

from builder.serializer import to_toon


class SerializerTests(unittest.TestCase):
    def test_to_toon_handles_lists_and_booleans(self):
        data = {
            "schemas": [
                {"content": {"text": "Hi", "bold": True}, "position": {"x": 10, "y": 20}},
                {"content": {"color": [0.1, 0.2, 0.3]}, "position": {"x": 0, "y": 0}},
            ]
        }

        output = to_toon(data)

        self.assertIn("true", output)
        self.assertIn("[ 0.1, 0.2, 0.3 ]", output)


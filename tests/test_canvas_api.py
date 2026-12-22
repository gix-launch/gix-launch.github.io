"""Run with: python3 -m unittest discover tests"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../scripts"))
import canvas_api  # noqa: E402

GROUPS = [{"name": "Gates ", "assignments": [{
    "name": "Gate 7: Test", "published": True, "due_at": "2027-01-14T07:59:59Z", "points_possible": 25,
    "description": None,
    "rubric": [{"description": "Map ", "points": 6, "long_description": None,
                "ratings": [{"description": "Exceeds", "points": 6, "long_description": "Good"}]}],
}, {"name": "No date", "published": False, "due_at": None, "points_possible": None}]}]


class CanvasApiTest(unittest.TestCase):
    def test_records_are_normalized(self):
        gate, undated = canvas_api.to_records(GROUPS)
        self.assertEqual((gate["group"], gate["due_at"], gate["points"], gate["body"]),
                         ("Gates", "2027-01-14T07:59:59", 25.0, ""))
        self.assertEqual(gate["rubric"]["criteria"][0]["name"], "Map")
        self.assertEqual(gate["rubric"]["criteria"][0]["levels"], [{"label": "Exceeds", "points": 6.0, "text": "Good"}])
        self.assertEqual((undated["published"], undated["due_at"], undated["rubric"]), (False, "", None))

    def load(self, text, env=None):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, env or {}, clear=True):
            path = os.path.join(d, ".env")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return canvas_api.load_config(path)

    def test_config_from_file_and_environment(self):
        text = "# note\nCANVAS_API_TOKEN='abc'\n"
        self.assertEqual(self.load(text), ("https://canvas.uw.edu", "abc"))
        self.assertEqual(self.load(text, {"CANVAS_API_TOKEN": "env"})[1], "env")

    def test_config_rejects_missing_token_and_plain_http(self):
        with self.assertRaises(canvas_api.CanvasError):
            self.load("CANVAS_API_TOKEN=\n")
        with self.assertRaises(canvas_api.CanvasError):
            self.load("CANVAS_API_TOKEN=abc\nCANVAS_BASE_URL=http://example.com\n")


if __name__ == "__main__":
    unittest.main()

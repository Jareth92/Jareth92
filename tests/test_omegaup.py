import io
import json
import unittest
import tempfile
import xml.etree.ElementTree as ET

from pathlib import Path
from unittest.mock import patch
from scripts import generate_omegaup as omega


class OmegaUpTests(unittest.TestCase):

    def mock_response(self, solved=118, rank=1672,
                      username="Jaretho", status="ok"):
        return io.BytesIO(json.dumps({
            "status": status,
            "username": username,
            "rankinfo": {
                "problems_solved": solved,
                "rank": rank,
            },
        }).encode("utf-8"))

    def test_collect_metrics(self):
        with patch.object(
            omega, "urlopen",
            return_value=self.mock_response()
        ):
            self.assertEqual(omega.collect(), (118, 1672))

    def test_valid_svg(self):
        root = ET.fromstring(omega.render(118, 1672))
        self.assertEqual(
            root.tag,
            "{http://www.w3.org/2000/svg}svg"
        )

    def test_metric_rendering(self):
        svg = omega.render(118, 1672)
        self.assertIn(">118</text>", svg)
        self.assertIn(">#1,672</text>", svg)

    def test_invalid_rank(self):
        with patch.object(
            omega, "urlopen",
            return_value=self.mock_response(rank=0)
        ):
            with self.assertRaises(ValueError):
                omega.collect()

    def test_invalid_solved_count(self):
        with patch.object(
            omega, "urlopen",
            return_value=self.mock_response(solved=-1)
        ):
            with self.assertRaises(ValueError):
                omega.collect()

    def test_unexpected_username(self):
        with patch.object(
            omega, "urlopen",
            return_value=self.mock_response(username="other")
        ):
            with self.assertRaises(RuntimeError):
                omega.collect()

    def test_api_error(self):
        with patch.object(
            omega, "urlopen",
            return_value=self.mock_response(status="error")
        ):
            with self.assertRaises(RuntimeError):
                omega.collect()

    def test_preserve_previous_svg(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "omega.svg"
            output.write_text("previous", encoding="utf-8")

            with patch.object(omega, "OUTPUT", output):
                with patch.object(
                    omega, "collect",
                    side_effect=RuntimeError("API unavailable")
                ):
                    with self.assertRaises(RuntimeError):
                        omega.main()

            self.assertEqual(
                output.read_text(encoding="utf-8"),
                "previous"
            )


if __name__ == "__main__":
    unittest.main()
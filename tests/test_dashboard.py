import unittest
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch

from scripts import generate_dashboard as dashboard


class DashboardTests(unittest.TestCase):

    def test_valid_svg(self):
        svg = dashboard.render([("Commits", 58)])
        root = ET.fromstring(svg)
        self.assertEqual(
            root.tag,
            "{http://www.w3.org/2000/svg}svg"
        )

    def test_metric_value(self):
        svg = dashboard.render([("Commits", 58)])
        self.assertIn(">58</text>", svg)

    def test_escape_xml(self):
        svg = dashboard.render([("A & B < C", 10)])
        ET.fromstring(svg)
        self.assertIn("A &amp; B &lt; C", svg)

    def test_collect_metrics(self):
        profile = {
            "public_repos": 6,
            "followers": 1,
            "following": 12,
        }

        graph = {
            "data": {
                "user": {
                    "contributionsCollection": {
                        "totalCommitContributions": 58,
                        "totalPullRequestContributions": 4,
                        "contributionCalendar": {
                            "totalContributions": 69
                        },
                    }
                }
            }
        }

        with patch.object(
            dashboard, "github_api",
            side_effect=[profile, graph]
        ):
            metrics = dict(dashboard.collect())

        self.assertEqual(metrics["Contributions"], 69)
        self.assertEqual(metrics["Commits"], 58)
        self.assertEqual(metrics["Repositories"], 6)

    def test_preserve_previous_svg_on_failure(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "stats.svg"
            output.write_text("previous", encoding="utf-8")

            with patch.object(dashboard, "OUTPUT", output):
                with patch.object(
                    dashboard, "collect",
                    side_effect=RuntimeError("API unavailable")
                ):
                    with self.assertRaises(RuntimeError):
                        dashboard.main()

            self.assertEqual(
                output.read_text(encoding="utf-8"),
                "previous"
            )


if __name__ == "__main__":
    unittest.main()
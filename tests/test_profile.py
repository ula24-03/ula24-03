"""Validate the project directory and local artwork rendered by GitHub."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text(encoding="utf-8")


class ProfileTests(unittest.TestCase):
    def test_local_artwork_exists_and_has_alt_text(self):
        images = re.findall(r'<img\b[^>]+>', README)
        self.assertTrue(images)
        for image in images:
            path = re.search(r'src="([^"]+)"', image).group(1)
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).is_file())
                self.assertRegex(image, r'alt="[^"]+"')

    def test_project_directory_links_each_application_once(self):
        directory = README.split("## Featured Projects\n", 1)[1].split("\n---", 1)[0]
        targets = re.findall(r'\]\(https://github\.com/ula24-03/([\w.-]+)\)', directory)
        self.assertCountEqual(targets, [
            "educore-crm-pro", "devtask-manager", "pc-system-monitor",
            "electronics-lab-pro", "database-studio", "jarvis-ai-pro",
        ])

    def test_portfolio_is_linked(self):
        self.assertIn('href="https://ula24-03.github.io/"', README)

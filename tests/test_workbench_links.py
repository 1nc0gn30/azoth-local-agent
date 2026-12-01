"""Tests for Shareable Workbench Links (v3.2.0).

Pins the ?tab=&engine=&mode=&q= contract between the copy control, the
one-shot applier, the real control IDs/options in public/index.html, plus the
3.2.0 release version pins.
"""

from __future__ import annotations

import re
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HTML = (REPO / "public" / "index.html").read_text()


class TestWorkbenchLinkWiring(unittest.TestCase):
    def test_share_button_present(self):
        self.assertIn('id="share-link-btn"', HTML)
        self.assertIn("onclick=\"copyWorkbenchLink()\"", HTML)

    def test_oneshot_applier(self):
        self.assertIn("function applyWorkbenchFromURL()", HTML)
        self.assertIn("function copyWorkbenchLink()", HTML)
        self.assertIn("__workbenchLinkConsumed", HTML)
        self.assertIn("applyWorkbenchFromURL();", HTML)

    def test_values_allowlisted_not_freeform(self):
        self.assertIn("WORKBENCH_TABS.includes(tab)", HTML)
        self.assertIn("selectOptionIfAllowed", HTML)

    def test_serialized_ids_exist_in_html(self):
        for cid in ("plan-engine", "plan-mode", "plan-prompt",
                    "panel-ducky", "panel-planner", "panel-schemas"):
            self.assertIn(f'id="{cid}"', HTML)

    def test_version_pinned(self):
        self.assertIn('"version": "3.2.0"', (REPO / "package.json").read_text())
        self.assertRegex((REPO / "pyproject.toml").read_text(),
                         re.compile(r'^version = "3\.2\.0"$', re.M))
        self.assertIn("AZOTH Local Archon Agent v3.2.0", HTML)


if __name__ == "__main__":
    unittest.main()

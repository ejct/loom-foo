"""Check the Git-hosted Claude marketplace entry without changing the release payload."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ClaudeMarketplaceTests(unittest.TestCase):
    def test_marketplace_points_to_existing_plugin(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(market["name"], "loom-foo")
        self.assertTrue(market["owner"]["name"])
        self.assertEqual(len(market["plugins"]), 1)
        entry = market["plugins"][0]
        self.assertEqual(entry["source"], "./")
        plugin_root = (ROOT / entry["source"]).resolve()
        self.assertEqual(plugin_root, ROOT)
        plugin = json.loads((plugin_root / ".claude-plugin/plugin.json").read_text())
        inventory = json.loads((plugin_root / "SKILL_INVENTORY.json").read_text())
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(plugin["version"], inventory["bundle_version"])
        self.assertEqual({p.parent.name for p in (plugin_root / "skills").glob("*/SKILL.md")},
                         {s["id"] for s in inventory["skills"]})

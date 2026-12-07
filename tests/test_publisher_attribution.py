"""Static candidate checks: publisher, old-brand exclusion, icons deferred."""
from __future__ import annotations
import json
import hashlib
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ("plugin.json", ".codex-plugin/plugin.json",
             ".claude-plugin/plugin.json", ".antigravity-plugin/plugin.json")
TEXT_SUFFIXES = {".md", ".json", ".yaml", ".yml", ".py", ".txt", ".sh"}


class PublisherAttributionCandidateTests(unittest.TestCase):
    def read(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def manifest(self, rel):
        return json.loads(self.read(rel))

    def test_publisher_identity_consistent_without_personal_email(self):
        for rel in MANIFESTS:
            with self.subTest(manifest=rel):
                source = self.manifest(rel)
                self.assertEqual(source["author"], {
                    "name": "ejct",
                    "url": "https://github.com/ejct",
                })
                self.assertNotIn("email", source["author"])
        root = self.manifest("plugin.json")
        codex = self.manifest(".codex-plugin/plugin.json")
        self.assertEqual("ejct", root["extensions"]["com.openai"]["interface"]["developerName"])
        self.assertEqual("ejct", codex["interface"]["developerName"])
        self.assertEqual(root["extensions"]["com.openai"]["interface"], codex["interface"])

    def test_current_community_license_and_historical_mit_notices(self):
        raw = (ROOT / "LICENSE").read_bytes()
        self.assertEqual(hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(), "3de445caf4b40c99f2f4316d8f4511c343b45deb")
        self.assertTrue(raw.decode().startswith("Loom-foo Community License 1.0"))
        attribution = self.read("ATTRIBUTION.md")
        self.assertIn("third-party", attribution)
        self.assertIn("Copyright (c) 2026 ejct and contributors", attribution)
        self.assertIn("Copyright (c) 2026 " + "Loom" + "Loom contributors", attribution)
        self.assertIn("The above copyright notice and this permission notice", attribution)

    def test_no_brand_retained_in_current_generic_source(self):
        old_name = "Loom" + "Loom"
        scanned = 0
        for path in ROOT.rglob("*"):
            if (not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES
                    or ".git" in path.relative_to(ROOT).parts):
                continue
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                text = path.read_text(encoding="utf-8")
                if path.relative_to(ROOT).as_posix() == "ATTRIBUTION.md":
                    text = "\n".join(line for line in text.splitlines() if line != "Copyright (c) 2026 " + old_name + " contributors")
                self.assertNotIn(old_name, text)
            scanned += 1
        self.assertGreater(scanned, 240)

    def test_reporting_boundaries_and_native_artwork(self):
        publisher = self.read("PUBLISHER.md")
        self.assertIn("no verified dedicated private privacy-contact channel", publisher)
        self.assertIn("only if enabled", publisher)
        self.assertIn("not yet verified", self.read("RELEASE_STATUS.md"))
        root = self.manifest("plugin.json")["extensions"]["com.openai"]["interface"]
        codex = self.manifest(".codex-plugin/plugin.json")["interface"]
        for iface in (root, codex):
            for key in ("logo", "composerIcon"):
                self.assertTrue((ROOT / iface[key]).is_file())
        self.assertTrue((ROOT / self.manifest(".antigravity-plugin/plugin.json")["logo"]).is_file())

    def test_rebranded_handoff_contract_is_not_an_old_protocol_claim(self):
        handoff = self.read("skills/loom-foo-handoff/SKILL.md")
        framing = self.read("skills/loom-foo-handoff/references/CHAT_TEXT_TRANSPORT.md")
        version = next(x["version"] for x in self.manifest("SKILL_INVENTORY.json")["skills"] if x["id"] == "loom-foo-handoff")
        self.assertIn(f'version: "{version}"', handoff)
        self.assertIn("Protocol: loom-foo Chat/Text Handoff v0.3", framing)

    def test_bundle_version_and_skill_versions(self):
        inventory = self.manifest("SKILL_INVENTORY.json")
        self.assertRegex(inventory["bundle_version"], r"^[0-9]+[.][0-9]+[.][0-9]+$")
        self.assertEqual({x["id"] for x in inventory["skills"]}, {p.name for p in (ROOT / "skills").iterdir() if p.is_dir()})
        for rel in MANIFESTS + ("gemini-extension.json",):
            with self.subTest(manifest=rel):
                self.assertEqual(inventory["bundle_version"], self.manifest(rel)["version"])


if __name__ == "__main__":
    unittest.main()

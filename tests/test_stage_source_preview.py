import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from stage_source_preview import stage


class SourcePreviewTests(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.home = Path(area.name)
        self.root = self.home / "source"
        (self.root / "release").mkdir(parents=True)
        self.skill = "skills/example/SKILL.md"
        self.doc = "README.md"
        bodies = {self.doc: b"Preview\n", self.skill: b"Example\n"}
        for name, data in bodies.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        self.write("SKILL_INVENTORY.json", {"bundle_version": "0.102.0"})
        self.write("release/0.101.0.json", {"files": {self.doc: "historic"}})
        self.preview = {"origin": "unapproved-source-preview", "approved_by_owner": False,
                        "bundle_version": "0.102.0",
                        "files": {n: hashlib.sha256(b).hexdigest() for n, b in bodies.items()}}
        self.write("release/0.102.0.preview.json", self.preview)
        self.out = self.home / "staged"

    def write(self, name, value):
        (self.root / name).write_text(json.dumps(value), encoding="utf-8")

    def test_stages_exact_files_without_approval_record(self):
        self.assertEqual(stage(self.root, self.out), 2)
        self.assertEqual((self.out / self.skill).read_bytes(), b"Example\n")
        self.assertFalse((self.out / "release").exists())

    def test_rejects_missing_path(self):
        (self.root / self.skill).unlink()
        with self.assertRaisesRegex(ValueError, "Preview path mismatch"):
            stage(self.root, self.out)
        self.assertFalse(self.out.exists())

    def test_rejects_changed_bytes(self):
        (self.root / self.skill).write_bytes(b"Changed")
        with self.assertRaisesRegex(ValueError, "Preview digest mismatch"):
            stage(self.root, self.out)
        self.assertFalse(self.out.exists())

    def test_rejects_wrong_version_and_approval_marker(self):
        for change, message in [({"bundle_version": "0.103.0"}, "Preview index version mismatch"),
                                ({"approved_by_owner": True}, "must be explicitly unapproved")]:
            with self.subTest(change=change):
                self.write("release/0.102.0.preview.json", self.preview | change)
                with self.assertRaisesRegex(ValueError, message):
                    stage(self.root, self.out)
                self.assertFalse(self.out.exists())

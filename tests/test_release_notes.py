import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]

class NotesReadback(unittest.TestCase):
    def test_only_line_ending_flexibility(self):
        source = "# Heading\n\nFeature text.\n\nЯк встановити\n"
        for body, should_pass in [
            (source, True), (source + "\n", True), (source.rstrip("\n"), True),
            (source.replace("\n", "\r\n"), True), (source.replace("Feature text.", "Older release."), False),
            (source.replace("# Heading", "Heading"), False), (source.replace("Як встановити", ""), False),
            (source.replace("Feature text.", "Feature  text."), False), (None, False),
        ]:
            with self.subTest(body=body), TemporaryDirectory() as d:
                review = Path(d)/"review"
                report = Path(d)/"report"
                review.write_text(source, encoding="utf-8")
                report.write_text(json.dumps({"body":body}), encoding="utf-8")
                result = subprocess.run([sys.executable,str(ROOT/"scripts/verify_release_notes.py"),str(review),str(report)], capture_output=True)
                self.assertEqual(result.returncode == 0, should_pass)

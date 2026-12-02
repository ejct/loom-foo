"""Public synthetic source/readback and oracle-permission checks; NOT observed ChatGPT/Codex/Claude runtime tests."""
import hashlib
from pathlib import Path
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
TASK = BASE / "skills/loom-foo-agent-task-design"
VERIFY = BASE / "skills/loom-foo-change-verification"
# Developer-only routing evaluator checks remain outside the public distribution.

class SourceAndReadbackTests(unittest.TestCase):
    def test_source_signed_slices_opt_in(self):
        method = (TASK / "references/PD_TASK_CONSTRUCTION.md").read_text()
        root = (TASK / "SKILL.md").read_text()
        for phrase in ("source-signed", "verbatim", "abridged", "source"):
            self.assertIn(phrase, (root + method).lower())
        self.assertIn("Do not force every short task", method)
        self.assertIn("disclose", method)

    def test_semantically_incomplete_delivery_guard(self):
        delivery=(TASK / "references/INPUT_AND_OUTPUT_DELIVERY.md").read_text()
        self.assertIn("SAVED_CONTENT_INCOMPLETE",delivery)
        self.assertIn("incomplete",delivery.lower())


class OraclePermissionTests(unittest.TestCase):
    def test_edited_test_oracle_is_detectable(self):
        with tempfile.TemporaryDirectory() as tmp:
            test = Path(tmp)/"acceptance.py"
            test.write_text("assert unauthorized_is_rejected()\n")
            baseline = hashlib.sha256(test.read_bytes()).hexdigest()
            test.write_text("assert True\n")
            self.assertNotEqual(baseline, hashlib.sha256(test.read_bytes()).hexdigest())

    def test_permission_claim_and_live_proof_distinguished(self):
        policy = (VERIFY / "references/VERIFIER_INTEGRITY.md").read_text()
        role = (TASK / "references/TASK_PROFILES_AND_ASSURANCE.md").read_text()
        for name in ("INSTRUCTION_ONLY", "HOST_ENFORCED_READ_ONLY", "NOT_CONFIRMED"):
            self.assertIn(name, policy)
        self.assertIn("INSTRUCTION_ONLY", role)
        self.assertIn("synthetic", policy.lower())
        self.assertIn("shell", policy.lower())

if __name__ == "__main__":
    unittest.main()

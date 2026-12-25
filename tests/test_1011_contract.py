from pathlib import Path
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from check_1011_contract import REQUIREMENTS, PREFIX, DOCS, CANONICAL, violations

class Test1011ReleaseContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        paths={PREFIX+p for tests in REQUIREMENTS.values() for p,_ in tests}
        paths.update(DOCS)
        paths.add("SKILL_INVENTORY.json")
        cls.subject={p:(ROOT/p).read_bytes() for p in paths}

    def test_subject(self):
        self.assertEqual(violations(self.subject),[])

    def test_absence_and_hollow_files(self):
        for path in self.subject:
            for mutation in (None,b"",b"# Empty entry\n",b"Unrelated guidance",b'{}'):
                with self.subTest(path=path,mutation=mutation):
                    item=self.subject.copy()
                    if mutation is None: del item[path]
                    else: item[path]=mutation
                    self.assertTrue(violations(item))

    def test_old_or_git_download_url(self):
        for docs in DOCS:
            for fallback in (b"https://github.com/ejct/loom-foo/archive/refs/heads/main.zip",CANONICAL.replace("0.101.1","0.101.0").encode()):
                with self.subTest(docs=docs,fallback=fallback):
                    item=dict(self.subject)
                    item[docs]=item[docs].replace(CANONICAL.encode(),fallback)
                    self.assertTrue(violations(item))

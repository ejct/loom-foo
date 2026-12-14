import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

SCRIPT=Path(__file__).resolve().parents[1]/'scripts'/'inspect_method_structure.py'
spec=importlib.util.spec_from_file_location('method_structure',SCRIPT)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class MethodStructure(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup); self.root=Path(self.tmp.name)
        self.ids=['loom-foo-a','loom-foo-b','loom-foo-c']
        (self.root/'SKILL_INVENTORY.json').write_text(json.dumps({'bundle_version':'0.1.0','skills':[{'id':i,'version':'0.1.0'} for i in self.ids]}))
        self.common='<!-- loom-foo Execution Lifecycle v0.2: shared L1 projection -->\n**Lifecycle.** Consult `loom-foo-b`.\n\n'
        for i in self.ids:
            p=self.root/'skills'/i/'SKILL.md'; p.parent.mkdir(parents=True)
            p.write_text('---\nname: '+i+'\ndescription: loom-foo-c\n---\n'+self.common+'# Method\n\nDo not consult `loom-foo-c` for ordinary tasks. Optional `loom-foo-other`.\n')
    def test_projection_not_local_edge(self):
        data=m.inspect(self.root); a=data['roots'][0]
        self.assertNotIn('loom-foo-b',a['local_name_mentions']); self.assertIn('loom-foo-c',a['local_name_mentions'])
        self.assertEqual(len(data['shared_projection_groups']),1); self.assertEqual(len(data['shared_projection_groups'][0]['members']),3)
    def test_negative_mention_not_dependency(self):
        d=m.inspect(self.root); a=d['roots'][0]; self.assertEqual(a['local_name_mentions']['loom-foo-c'],[10]); self.assertIn('not dependencies',d['meaning'])
    def test_outside_inventory(self):
        a=m.inspect(self.root)['roots'][0]; self.assertIn('loom-foo-other',a['names_outside_inventory'])
    def test_missing_root(self):
        (self.root/'skills'/'loom-foo-b'/'SKILL.md').unlink(); self.assertRaises(ValueError,m.inspect,self.root)
    def test_distinct_projection_body(self):
        p=self.root/'skills'/'loom-foo-b'/'SKILL.md'; p.write_text(p.read_text().replace('**Lifecycle.**','**Changed lifecycle.**')); self.assertEqual(len(m.inspect(self.root)['shared_projection_groups']),2)
    def test_source_mutation_changes_index(self):
        before=m.render(m.inspect(self.root)); p=self.root/'skills'/'loom-foo-a'/'SKILL.md'; p.write_text(p.read_text()+'\nConsult `loom-foo-b`.\n'); self.assertNotEqual(before,m.render(m.inspect(self.root)))
    def test_nonrelation_text_changes_root_fingerprint(self):
        before=m.render(m.inspect(self.root)); p=self.root/'skills'/'loom-foo-a'/'SKILL.md'; p.write_text(p.read_text()+'\nOther text.\n'); self.assertNotEqual(before,m.render(m.inspect(self.root)))
    def test_duplicate_inventory(self):
        p=self.root/'SKILL_INVENTORY.json'; j=json.loads(p.read_text()); j['skills'].append(j['skills'][0]); p.write_text(json.dumps(j)); self.assertRaises(ValueError,m.inspect,self.root)
    def test_extra_root(self):
        p=self.root/'skills'/'loom-foo-extra'/'SKILL.md'; p.parent.mkdir(); p.write_text('# Extra'); self.assertRaises(ValueError,m.inspect,self.root)
    def test_self_mentions_excluded(self):
        self.assertNotIn('loom-foo-a',m.inspect(self.root)['roots'][0]['local_name_mentions'])
    def test_determinism(self): self.assertEqual(m.render(m.inspect(self.root)),m.render(m.inspect(self.root)))

class CheckoutFreshness(unittest.TestCase):
    def test_committed_map_matches_checkout(self):
        root=SCRIPT.parent.parent
        self.assertEqual((root/'METHOD_MAP.md').read_bytes(),m.render(m.inspect(root)).encode('utf-8'))

if __name__=='__main__': unittest.main()

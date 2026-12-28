import copy, importlib.util, json, unittest
from pathlib import Path
root=Path(__file__).resolve().parents[1]
studio=root/'.agents/skills/ai-film-studio'
spec=importlib.util.spec_from_file_location('checker',studio/'scripts/check_manifest.py')
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
base=json.loads((studio/'references/example-manifest.json').read_text(encoding='utf-8'))
class TestManifest(unittest.TestCase):
    def case(self): return copy.deepcopy(base)
    def test_good(self): self.assertEqual(mod.check(self.case()),[])
    def test_overlap(self):
        m=self.case(); m['shots'][1]['start_frame']=110; self.assertTrue(mod.check(m))
    def test_unknown_asset(self):
        m=self.case(); m['shots'][0]['asset_ids']=['missing']; self.assertTrue(mod.check(m))
    def test_approved_without_evidence(self):
        m=self.case(); m['shots'][0]['status']='approved'; self.assertTrue(mod.check(m))
    def test_bypass(self):
        m=self.case(); m['stage']='G5'; self.assertTrue(mod.check(m))
    def test_closed_without_retest(self):
        m=self.case(); m['issues']=[{'id':'x','shot_id':'E01-S001','severity':'P1','status':'closed'}]; self.assertTrue(mod.check(m))
    def test_blocking_defect(self):
        m=self.case(); m['stage']='G8'; m['approval_evidence']={f'G{i}':'demo' for i in range(8)}
        for a in m['assets']: a['approved']=True
        for s in m['shots']: s.update(status='approved',evidence='demo')
        m['issues']=[{'id':'x','shot_id':'E01-S001','severity':'P0','status':'open'}]
        self.assertIn('unclosed blocking defects',mod.check(m))
    def test_bad_shapes(self): self.assertTrue(mod.check({'shots':[42]}))
if __name__=='__main__': unittest.main()

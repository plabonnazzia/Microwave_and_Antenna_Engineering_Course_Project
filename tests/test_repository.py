"""Configuration, data validation, CLI and repository regression tests."""
import copy,json,math,subprocess,sys,tempfile,unittest
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'tools'))
from analyze_s11 import load_csv,metrics,svg_plot
from build_projects import validate,macro
from check_repository import check,macro_errors

class ExtendedAnalysisTests(unittest.TestCase):
    def csv_check(self,text):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'data.csv';p.write_text(text);return load_csv(p)
    def test_threshold_touch_is_not_band(self):
        self.assertEqual(metrics([(0.8,-5),(0.9,-10),(1,-5)])['bands'],[])
    def test_threshold_plateau_is_not_band(self):
        self.assertEqual(metrics([(0.8,-5),(0.9,-10),(1,-10),(1.1,-5)])['bands'],[])
    def test_all_threshold(self):
        self.assertEqual(metrics([(0.8,-10),(1,-10)])['bands'],[])
    def test_boundary_touch_is_not_band(self):
        self.assertEqual(metrics([(0.8,-5),(1,-10)])['bands'],[])
    def test_plateau_then_below(self):
        b=metrics([(0.8,-5),(0.9,-10),(1,-10),(1.1,-15),(1.2,-5)])['bands'][0]
        self.assertAlmostEqual(b['low_ghz'],.9);self.assertAlmostEqual(b['high_ghz'],1.15)
    def test_left_clipped(self):
        self.assertTrue(metrics([(.8,-15),(1,-5)])['bands'][0]['range_limited'])
    def test_nan_and_inf(self):
        for value in ['nan','inf','-inf']:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):self.csv_check(f'frequency_ghz,s11_db\n.8,-5\n1,{value}\n')
    def test_missing_columns(self):
        with self.assertRaises(ValueError):self.csv_check('frequency,s11\n.8,-5\n1,-15\n')
    def test_missing_value(self):
        with self.assertRaises(ValueError):self.csv_check('frequency_ghz,s11_db\n.8,-5\n1,\n')
    def test_duplicate_frequency(self):
        with self.assertRaises(ValueError):self.csv_check('frequency_ghz,s11_db\n1,-5\n1,-15\n')
    def test_negative_frequency(self):
        with self.assertRaises(ValueError):self.csv_check('frequency_ghz,s11_db\n-1,-5\n1,-15\n')
    def test_one_sample(self):
        with self.assertRaises(ValueError):metrics([(1,-15)])
    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):metrics([(.8,-5),(1,-15)],float('nan'))
    def test_svg(self):
        svg=svg_plot([(.8,-5),(1,-15)],'Test <filter> & data')
        element=ET.fromstring(svg);self.assertTrue(element.tag.endswith('svg'));self.assertIn('&amp;',svg)
    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'data.csv';p.write_text('frequency_ghz,s11_db\n.8,-5\n.9,-15\n1,-5\n');out=Path(d)/'out'
            result=subprocess.run([sys.executable,str(ROOT/'tools/analyze_s11.py'),str(p),'--out',str(out)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            self.assertEqual(json.loads((out/'s11_metrics.json').read_text())['sample_count'],3)
            ET.parse(out/'s11.svg')

class BuildTests(unittest.TestCase):
    def config(self,project='03_Triple_Slot_Patch'):
        return json.loads((ROOT/project/'config/design.json').read_text())
    def test_defaults(self):
        for name in ['01_Rectangular_Patch','02_E_Shaped_Patch','03_Triple_Slot_Patch']:validate(self.config(name))
    def test_materials_and_margins(self):
        for key,value in [('epsR',0),('tanD',-1),('sigmaCu',0),('marginX',-1),('marginTop',-1),('Wp',float('nan')),('f0',2),('fmin',2),('h',True)]:
            with self.subTest(key=key):
                c=self.config();c['parameters'][key]=value
                with self.assertRaises(ValueError):validate(c)
    def test_invalid_override_rejected(self):
        c=self.config()
        with self.assertRaises(ValueError):macro(c,{'L':1000})
    def test_override_does_not_mutate(self):
        c=self.config();before=copy.deepcopy(c);macro(c,{'L':75});self.assertEqual(c,before)
    def test_presets(self):
        for length in [75,76.5,83.65]:macro(self.config(),{'L':length})
    def test_rectangular_needs_no_slot_width(self):
        c=self.config('01_Rectangular_Patch');c['parameters'].pop('Ws',None);validate(c);macro(c)
    def test_invalid_monitor(self):
        c=self.config();c['farfield_monitors_ghz']=[5]
        with self.assertRaises(ValueError):validate(c)
    def test_generator_cli(self):
        import shutil
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);(root/'tools').mkdir()
            shutil.copy2(ROOT/'tools/build_projects.py',root/'tools/build_projects.py')
            for name in ['01_Rectangular_Patch','02_E_Shaped_Patch','03_Triple_Slot_Patch']:
                for sub in ['config','figures','macros']:(root/name/sub).mkdir(parents=True)
                shutil.copy2(ROOT/name/'config/design.json',root/name/'config/design.json')
            result=subprocess.run([sys.executable,str(root/'tools/build_projects.py')],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            for name in ['01_Rectangular_Patch','02_E_Shaped_Patch','03_Triple_Slot_Patch']:
                ET.parse(root/name/'figures/geometry.svg')
                self.assertTrue((root/name/'macros/build_antenna.mcs').is_file())
    def test_bad_feed(self):
        c=self.config();c['parameters']['feedInsetPort']=500
        with self.assertRaises(ValueError):validate(c)
    def test_unknown_topology(self):
        c=self.config();c['topology']='unknown'
        with self.assertRaises(ValueError):validate(c)

class CheckerTests(unittest.TestCase):
    def test_current_repository(self):self.assertEqual(check(ROOT),[])
    def test_missing_repository(self):
        with tempfile.TemporaryDirectory() as d:self.assertTrue(check(d))
    def test_direct_waveguide_detected(self):
        source='Sub Main()\nWith DiscretePort\nEnd With\nWith Port\nEnd With\nEnd Sub'
        self.assertTrue(any('waveguide' in s for s in macro_errors(source)))
    def test_encoded_waveguide_detected(self):
        source='Sub Main()\nhst = "With DiscretePort"\nhst = "With Port"\nEnd Sub'
        self.assertTrue(any('waveguide' in s for s in macro_errors(source)))
    def test_comment_does_not_define_port(self):
        self.assertTrue(any('Missing discrete' in s for s in macro_errors("Sub Main()\n' With DiscretePort\nEnd Sub")))
    def test_generated_macro(self):
        c=json.loads((ROOT/'03_Triple_Slot_Patch/config/design.json').read_text());self.assertEqual(macro_errors(macro(c)),[])


class ReleaseTests(unittest.TestCase):
    def test_native_baseline(self):
        from release_checks import check_list
        count,errors=check_list(ROOT,ROOT/'releases/native_files.sha256')
        self.assertGreater(count,0);self.assertEqual(errors,[])
    def test_checksum_detects_change(self):
        from release_checks import check_list,digest
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);p=root/'model.cst';p.write_bytes(b'original')
            manifest=root/'hashes';manifest.write_text(digest(p)+'  model.cst\n')
            self.assertEqual(check_list(root,manifest)[1],[])
            p.write_bytes(b'changed');self.assertTrue(check_list(root,manifest)[1])
    def test_repository_cli(self):
        p=subprocess.run([sys.executable,str(ROOT/'tools/check_repository.py')],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stdout+p.stderr)

if __name__=='__main__':unittest.main()

from studio import make, check, export
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest,json

class Test(unittest.TestCase):
 def test_outputs(self):
  with TemporaryDirectory() as d:
   for title in ['Hỗ trợ','Kháng cự','Phá đỉnh giả','FVG tăng','M5 tăng H1 giảm','Hỗ trợ và kháng cự']:
    p=make(title,27); export(p,Path(d))
    self.assertEqual(json.loads(Path(d,'plan.json').read_text()),p)
    self.assertIn('00:00:27,000',Path(d,'captions.srt').read_text())
    self.assertNotIn('__PLAN__',Path(d,'index.html').read_text())
 def test_examples(self):
  for name in ['Hỗ trợ','Kháng cự']:
   p=make(name,24);o,h,l,c=p['bars'][-1];a,z=p['beats'][1]['zone']
   self.assertTrue(l<a<z<c if name=='Hỗ trợ' else c<a<z<h)
 def test_invalid(self):
  for field,value in [('start',1),('count',55),('anchor',2),('fx','unknown')]:
   p=make('Hỗ trợ',24);p['beats'][1][field]=value
   with self.assertRaises(ValueError): check(p)
  p=make('FVG',24);p['bars'][2][2]=102
  with self.assertRaises(ValueError): check(p)
  p=make('M5 H1',24);p['bars'][0][1]=0
  with self.assertRaises(ValueError): check(p)
  with self.assertRaises(ValueError): make('chủ đề lạ',24)
if __name__=='__main__': unittest.main()

import json, unittest
from pathlib import Path
from build import validate
class TestEpisode(unittest.TestCase):
 def setUp(self):
  self.d=json.loads(Path(__file__).with_name('example.json').read_text(encoding='utf-8'))
 def test_total(self):
  validate(self.d)
  self.assertEqual(sum(self.d['trades']),-2)
 def test_bad_input(self):
  for key,value in [('months',[1]*10),('hours',[15,2]),('trades',[1]*10),('scenes',[])]:
   with self.assertRaises(ValueError):validate({**self.d,key:value})
 def test_bad_price(self):
  self.d['lossBars'][-1][2]=98
  with self.assertRaises(ValueError):validate(self.d)
 def test_ohlc(self):
  self.d['bars'][-1][1]=103
  with self.assertRaises(ValueError):validate(self.d)
if __name__=='__main__':unittest.main()

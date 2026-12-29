import unittest
from build import validate
from route import route
class Director(unittest.TestCase):
 def test_routes(self):
  for brief,name in [('Gỡ lỗ','decision'),('USDJPY thứ Tư','weekday'),('tỷ lệ thắng','payoff'),('FVG','chart')]:
   self.assertEqual(route(brief)['route'],name)
 def test_slots(self):
  d=dict(scenes=[['week','Thứ','Ngày'],['ledger','Lời lỗ','Số']],days=[2,4],trades=[10,-17])
  validate(d)
  for key,val in [('days',[8]),('actors',{'ledger':'Welcome_Wave'}),('trades',[])]:
   with self.assertRaises(ValueError):validate({**d,key:val})
if __name__=='__main__':unittest.main()

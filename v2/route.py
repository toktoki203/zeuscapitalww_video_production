"""Suggest an edit from a Vietnamese brief. Does not invent prices or results."""
import argparse,json,unicodedata,re
from pathlib import Path
def route(brief):
 s=unicodedata.normalize('NFD',brief.lower().replace('đ','d'))
 s=''.join(c for c in s if not unicodedata.combining(c))
 if re.search(r'\b(nhoi|go lo|chay tai khoan|tam ly|muc tieu|trung binh gia|go gac)\b',s):
  return dict(route='decision',beats=['chart','risk','ledger','end'],actors={'risk':'Determined_Pose','end':'Hero_ArmsCrossed'},verify='Phân biệt lỗ đang mở và đã đóng. Chỉ ghi sổ lệnh đã đóng.')
 if re.search(r'\b(thu (hai|ba|tu|nam|sau|[2-6])|dau tuan|cuoi tuan|ngay trong tuan)\b',s):
  return dict(route='weekday',beats=['week','chart','risk','ledger','end'],actors={'chart':'Pointing_Chart','end':'Hero_ArmsCrossed'},verify='Ghi thứ, múi giờ, kỳ mẫu, chi phí. Không suy ra quy luật từ một tuần.')
 if re.search(r'ty le thang|win ?rate|thang .*lo',s):
  return dict(route='payoff',beats=['score','chart','risk','compare','columns','equity','formula','end'],actors={'compare':'Determined_Pose','end':'Hero_ArmsCrossed'},verify='Đối chiếu lời trung bình, lỗ trung bình và tổng trước phí.')
 return dict(route='chart',beats=[],actors={},verify='Dùng studio.py cho bài nến, xác định dữ liệu trước khi chọn hiệu ứng.')
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('brief')
 a=p.parse_args()
 print(json.dumps(route(a.brief),ensure_ascii=False,indent=2))

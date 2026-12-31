"""Suggest an edit from a Vietnamese brief. Does not invent prices or results."""
import argparse,json,unicodedata,re
from pathlib import Path
def _plan(brief):
 s=unicodedata.normalize('NFD',brief.lower().replace('đ','d'))
 s=''.join(c for c in s if not unicodedata.combining(c))
 if re.search(r'\b(nhoi|go lo|chay tai khoan|tam ly|muc tieu|trung binh gia|go gac|revenge trading|averaging down|chasing losses)\b',s):
  return dict(route='decision',beats=['chart','risk','ledger','end'],actors={'risk':'Determined_Pose','end':'Hero_ArmsCrossed'},verify='Phân biệt lỗ đang mở và đã đóng. Chỉ ghi sổ lệnh đã đóng.')
 if re.search(r'\b(thu (hai|ba|tu|nam|sau|[2-6])|dau tuan|cuoi tuan|ngay trong tuan|weekday|monday|tuesday|wednesday|thursday|friday)\b',s):
  return dict(route='weekday',beats=['week','chart','risk','ledger','end'],actors={'chart':'Pointing_Chart','end':'Hero_ArmsCrossed'},verify='Ghi thứ, múi giờ, kỳ mẫu, chi phí. Không suy ra quy luật từ một tuần.')
 if re.search(r'ty le thang|win ?rate|thang .*lo',s):
  return dict(route='payoff',beats=['score','chart','risk','compare','columns','equity','formula','end'],actors={'compare':'Determined_Pose','end':'Hero_ArmsCrossed'},verify='Đối chiếu lời trung bình, lỗ trung bình và tổng trước phí.')
 return dict(route='chart',beats=['chart','level','reveal','contrast','end'],actors={},verify='Dùng studio.py cho bài nến, xác định dữ liệu trước khi chọn hiệu ứng.')
# Editorial cues only. These are not renderer fx identifiers.
def route(brief):
 plan = _plan(brief)
 sources = {
  'R1': [('0–2','Mở ngay tại mốc cần giải thích'),
         ('8–12.5','Khoanh dữ liệu biết trước khi đặt nhãn'),
         ('12.5–16','Đồng bộ số và hình với dữ liệu Zeus'),
         ('26','Giữ quy tắc, thay một biến và thử phản ví dụ')],
  'R2': [('0–30','Chọn ngày rồi mở chart'),
         ('105–145','So cùng đơn vị và xem ca bất lợi'),
         ('180–225','Tách kỳ, hiện mẫu số và giới hạn')],
  'R3': [('0–16','Nêu kỳ vọng và trạng thái đầu'),
         ('18–40','Giữ mốc khi giá đi ngược'),
         ('42–65','Hiện hệ quả từng quyết định'),
         ('66–87','Đối chiếu và nêu giới hạn')]
 }
 key = {'weekday':'R2','decision':'R3'}.get(plan['route'],'R1')
 plan.update(reference_id=key, source_notes='reference.md' if key=='R1' else 'v2/README.md',
             source_url='https://www.tiktok.com/@kyluatnen.vtmarkets/video/7722397236755172628' if key=='R1' else None,
             edit_map=[dict(source_seconds=t,action=a) for t,a in sources[key]])
 return plan

if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('brief')
 a=p.parse_args()
 print(json.dumps(route(a.brief),ensure_ascii=False,indent=2))

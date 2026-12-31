# ZeusCapitalww · Định hướng và quy trình sản xuất

ZeusCapitalww giúp trader đọc được bằng chứng trên biểu đồ, tự kiểm tra giả thuyết và quản trị rủi ro. Mỗi tập trả lời một câu hỏi, chỉ ra một điều kiện làm nhận định sai và để lại một thao tác người xem có thể thử.

## 1. Chọn kênh trước khi viết

| Đích | Nội dung | Lời mời cuối bài | Chỉ số theo dõi |
|---|---|---|---|
| TikTok, Reels và Facebook VN | Một bẫy nến, câu đố hoặc lỗi tâm lý bằng tiếng Việt | Lưu checklist hoặc trả lời câu hỏi | Tỷ lệ xem hết, lượt lưu |
| X và YouTube Global | Thread, Shorts hoặc phân tích dài bằng tiếng Anh | Xem bài đầy đủ hoặc thử công cụ qua bio | Thời gian xem, lượt dùng thử |
| Cộng đồng Zeus | Nhật ký sau phiên, demo bộ lọc, bài tập replay | Gửi nhận xét kèm bằng chứng | Người quay lại sau 7 và 30 ngày |

Đây là phân tuyến cho nội dung mới. Giữ kênh Việt hiện hữu riêng nếu tiếp tục dùng. Một kênh dùng một ngôn ngữ. Khi bản địa hóa, tạo bản riêng cho lời, giọng, chữ trên chart, phụ đề, bìa và metadata. Nếu chưa có đích, soạn bản VN và ghi rõ chưa chọn kênh đăng.

Tách kênh liên doanh hoàn phí khỏi Zeus ở tài khoản quản trị, danh sách khách, tracking, link, giọng đọc, mẫu chart và nơi lưu file. Không liên kết chéo. Giữ dữ liệu khách hàng, thỏa thuận và thông tin đối tác ngoài repo.

## 2. Từ chủ đề tới bản duyệt

1. Ghi brief theo mẫu bên dưới. Kiểm tra kho tập cũ để tránh trùng. Chạy `python v2/route.py "mô tả"` ở gốc repo. Kiểm tra gợi ý theo chủ đề và kênh trước khi chọn cảnh.
2. Chọn một trụ cột gồm cấu trúc giá, thanh khoản, tâm lý, quản trị rủi ro hoặc kiểm chứng công cụ. Clip thu hút thường 30–60 giây. Bài cần nhiều bước có thể dài hơn, ưu tiên dưới 5 phút với Shorts. Brief cụ thể được ưu tiên.
3. Mở ngay ở tình huống cần quyết định. Cho người xem thấy dữ kiện theo thứ tự thời gian, dừng trước lúc có kết quả, rồi giải thích điều kiện xác nhận và phản ví dụ. Demo Zeus Desk phải nêu đầu vào, giới hạn và trường hợp bộ lọc sai.
4. Ghi “Mô phỏng giáo dục” hoặc “Educational simulation” trên chart giả lập. Với dữ liệu thật, lưu nguồn, mã, khung, múi giờ và khoảng thời gian. Kiểm tra OHLC, nến đã đóng và thời điểm tín hiệu xuất hiện. Không dùng dữ liệu tương lai để minh họa quyết định trước đó.
5. Dùng [V1](.agents/skills/zeus-shorts/SKILL.md) cho bài nến và [V2](v2/README.md) cho cảnh có hỗ trợ tương ứng. Căn cue theo giọng thật. Kiểm tra bản dọc 1080×1920 ở 30 fps trên điện thoại, cả khi tắt tiếng. Xem bìa trong [khung kiểm tra](thumbnails/check.html).
6. Soát cả hình, audio, watermark, caption và mô tả. Loại crypto, tên/logo sàn, link ref, hoàn phí, kêu gọi nạp tiền, hứa lợi nhuận và tín hiệu mua bán trực tiếp khỏi social Zeus. Không che giấu quan hệ tài trợ. Nếu có nghĩa vụ công bố, xử lý trước khi duyệt.
7. Lưu riêng từng tập và ngôn ngữ. Phân biệt storyboard, preview, bản duyệt và bản đã đăng. Chỉ đăng khi chủ kênh cho phép.

**Ví dụ** — “Râu nến xuyên hỗ trợ đã đủ kết luận gãy chưa?” Mở ở cú xuyên đáy, dừng trước khi đóng nến, so sánh hai kịch bản đóng trong và ngoài vùng. Kết bằng câu hỏi “Điều gì sẽ khiến anh đổi nhận định ở nến tiếp theo?” Không suy ra chắc chắn đảo chiều.

## 3. Tra cứu asset

Trong Google Drive của chủ kênh, mở `zeuscapitalww/`. Dùng tên đường dẫn để giữ liên kết kho riêng ngoài Git.

| Đường dẫn | Cách dùng |
|---|---|
| 00_BRAND_REFERENCE/ZeusCapitalww_Original_Brandboard_MASTER.png | Đối chiếu màu và nhân vật Zeus chibi tóc vàng, không râu, áo Hy Lạp trắng viền vàng, vòng tay xanh. |
| 01_MASCOT_TRANSPARENT/ | Đồng bộ cục bộ rồi trỏ ZEUS_ASSETS tới thư mục. Dùng Pointing_Chart để chỉ mốc, Determined_Pose để cảnh báo, Hero_ArmsCrossed, Welcome_Wave hoặc Thumbs_Up để kết. Tối đa hai lần xuất hiện. Loại Holding_BTC. |
| 02_LOGO_REFERENCE/ | Hai ảnh crop wordmark và nắm tay tia sét chỉ để đối chiếu. Kiểm tra nền trong suốt và phê duyệt trước khi dùng logo xuất bản. |
| 03_MASCOT_AI_GENERATED_VARIANTS/ | Chỉ dùng thử nghiệm. Không tự thay nhân vật gốc. |
| 04_CREATIVE_STUDIO/ | Đọc README_QUICKSTART.md và ALL_PROMPTS_COMBINED.md. Gói Longform V1.5 và skill.zip dùng đối chiếu phiên bản. |
| zeuscapital/short/ | So nhịp với Trend, Volume, Wyckoff. ICT01 có preview, thumbnail, SRT, QA và ZIP nguồn Remotion. Kiểm tra trạng thái duyệt và quyền âm thanh trước khi tái dùng. |
| [Bìa chuẩn](thumbnails/README.md) và [ghi chú nhịp](reference.md) | Dùng reference.webp để so bố cục. Chỉ học nhịp kể từ clip bên ngoài, tự dựng lại hình và lời. |

Ghi tên file, phiên bản, quyền sử dụng và cảnh dùng trong hồ sơ riêng. Thiếu pose thì dừng bản render dùng pose đó. Không đưa PNG riêng, âm thanh riêng, token hoặc dữ liệu khách vào Git.

## 4. Chuyển đổi và hồ sơ năng lực

Bio dẫn tới trang giới thiệu công cụ. Tách hai lựa chọn dự kiến là quyền truy cập do đối tác tài trợ và Pro độc lập với sàn. Công bố khoản hoa hồng, điều kiện, chi phí và giới hạn khu vực trước khi người dùng chọn. Chưa công bố giá, ngưỡng nạp hay volume khi chưa được duyệt. Không yêu cầu vừa mua Pro vừa gắn ref. Zeus không triển khai hoàn phí.

Báo cáo BD dùng số liệu tổng hợp theo kênh và nhóm người dùng cùng thời điểm tham gia, từ lượt thử tới kích hoạt và giữ chân. Chỉ ghi FTD, active trader và volume khi có dữ liệu xác minh. Hồ sơ research lưu giả thuyết, nguồn dữ liệu, chi phí, drawdown, kiểm thử ngoài mẫu và các ca thất bại. Tách kết quả mô phỏng khỏi giao dịch thật.

## Mẫu brief theo tập

- ID / kênh / ngôn ngữ / thời lượng / mục tiêu
- Câu hỏi mở / dữ kiện / điều kiện xác nhận / phản ví dụ
- Dữ liệu thật hay mô phỏng / nguồn / mốc thời gian
- File tham chiếu / pose / giọng / quyền nhạc và SFX
- CTA / chỉ số đánh giá / trạng thái duyệt / lỗi còn lại

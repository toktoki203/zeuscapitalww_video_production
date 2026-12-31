# ZeusCapitalww · Shorts Studio

[Bắt đầu tại đây · Định hướng kênh, kho asset Drive, mẫu brief và checklist xuất bản](GUIDELINES.md)

[Thumbnail dọc · Mẫu chuẩn, prompt và cách kiểm tra vùng an toàn](thumbnails/README.md)

## V2.1 · Zeus và hai cách kể mới

Chạy `python v2/route.py "Vì sao càng gỡ lỗ càng mất nhiều?"` để gợi ý cảnh và vai Zeus. [Hướng dẫn, mốc tham chiếu và cách nạp PNG](v2/README.md#v21).
## V2 · Dựng video có tiếng

[Xem cách dựng](v2/README.md) và [timeline 46,5 giây](v2/timeline.md). Ví dụ thắng 8 trên 10 lệnh vẫn lỗ dùng 10 cảnh, giọng theo từng câu, nhạc tự hạ dưới lời và SFX theo frame. Tệp âm thanh riêng nằm trong gói bàn giao.

## V1 · Video nến
Trong Codex, mở repo và nhập **$zeus-shorts Hỗ trợ bị xuyên thủng, đã gãy chưa? 30 giây**. Xem [hướng dẫn dựng](.agents/skills/zeus-shorts/SKILL.md), [phân tích video mẫu](reference.md) và [ví dụ](examples/support.md).

Chạy thử offline bằng Python 3.9+ từ thư mục gốc

    python studio.py "Hỗ trợ bị xuyên thủng, đã gãy chưa?" --seconds 30 --out build
    python -m http.server 8000

Mở http://localhost:8000/build/ để phát, tua và kiểm tra từng cue. Thư mục đầu ra có index.html độc lập, plan.json, guide.md, voice.txt và captions.srt. Mốc thời gian dự kiến cho tới khi có giọng thật. Preview đồ họa không tiếng.

CLI có mẫu hỗ trợ, kháng cự, phá đỉnh giả, FVG tăng và M5/H1. Với chủ đề khác hoặc yêu cầu riêng, dùng skill để viết JSON theo ví dụ rồi chạy `python studio.py --plan custom.json --out build`. CLI chỉ chọn mẫu theo từ khóa, không tự nghiên cứu hay suy diễn kết quả. Để căn theo giọng, sửa start/end theo giây trong từng beat và chạy lại --plan. Có thể truyền --timings timings.json chứa danh sách các cặp [start,end] liên tục theo từng câu, bắt đầu từ 0. Đặt điểm nhấn bằng anchor (tỉ lệ thời gian trong câu).

Xuất MP4 bằng Node 20+, Python và FFmpeg

    npm install --no-save @napi-rs/canvas
    python render.py build
    python render.py build --audio mix.wav

Audio là bản phối hoàn chỉnh người dùng chuẩn bị. Chạy python test_studio.py để kiểm tra. Không kèm tài sản của video tham chiếu. Wordmark chữ dùng cho preview. Thay bằng brand kit đã duyệt khi làm bản phát hành.

[Tải HTML bằng nút Download raw file rồi mở trong trình duyệt](examples/support.html) để thử ngay. [Timeline JSON](examples/support.json) và [phân tích nhịp](reference.md) có thể xem trực tiếp trên GitHub. Ví dụ dài 24 giây. Cảnh đo chênh lệch bắt đầu sau khi giá đóng cửa đã được chỉ rõ.

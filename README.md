# ZeusCapitalww · Shorts Studio

Trong Codex, mở repo và nhập **$zeus-shorts Hỗ trợ bị xuyên thủng, đã gãy chưa? 30 giây**. Xem [hướng dẫn dựng](.agents/skills/zeus-shorts/SKILL.md), [phân tích video mẫu](reference.md) và [ví dụ](examples/support.md).

Chạy thử offline bằng Python 3.9+ từ thư mục gốc

    python studio.py "Hỗ trợ bị xuyên thủng, đã gãy chưa?" --seconds 30 --out build
    python -m http.server 8000

Mở http://localhost:8000/build/ để phát, tua và kiểm tra từng cue. Thư mục đầu ra có index.html độc lập, plan.json, guide.md, voice.txt và captions.srt. Mốc thời gian dự kiến cho tới khi có giọng thật. Preview đồ họa không tiếng.

CLI có mẫu hỗ trợ, kháng cự, phá đỉnh giả, FVG tăng và M5/H1. Với chủ đề khác hoặc yêu cầu riêng, dùng skill để viết JSON theo ví dụ rồi chạy `python studio.py --plan custom.json --out build`. CLI chỉ chọn mẫu theo từ khóa, không tự nghiên cứu hay suy diễn kết quả. Để căn theo giọng, sửa start/end theo giây trong từng beat và chạy lại --plan. Có thể truyền --timings timings.json chứa danh sách các cặp [start,end] liên tục theo từng câu, bắt đầu từ 0. Đặt điểm nhấn bằng anchor (tỉ lệ thời gian trong câu).

Xuất MP4 bằng Python Playwright, Chromium và FFmpeg

    pip install playwright
    playwright install chromium
    python render.py build
    python render.py build --audio mix.wav

Audio là bản phối hoàn chỉnh người dùng chuẩn bị. Dùng --chromium /đường/dẫn nếu có Chromium hệ thống. Chạy python test_studio.py để kiểm tra. Không kèm tài sản của video tham chiếu. Wordmark chữ dùng cho preview. Thay bằng brand kit đã duyệt khi làm bản phát hành.

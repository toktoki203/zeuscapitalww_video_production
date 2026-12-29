# Thắng 8 trên 10 lệnh vẫn lỗ?

Ví dụ giáo dục với đơn vị giả định, cùng khối lượng, chưa trừ phí. Giờ và tháng chỉ minh họa cách ghi nhật ký. Không có kết quả kiểm định thị trường thật.

## Dựng lại từ thư mục gốc

Cần Python 3.10+, Node 20+, FFmpeg và ffprobe trên PATH, font DejaVu Sans. Dùng môi trường hỗ trợ UTF-8.

    python -m pip install numpy scipy
    npm install --no-save @napi-rs/canvas@0.1.100
    python v2/test_v2.py
    python v2/render.py runs/gold

Lệnh cuối dùng plan.json và mix.wav trong ZIP, xuất lại runs/gold/preview.mp4. MP4 gốc nằm riêng ở thư mục gốc. Để tạo lại cả timeline lẫn âm thanh từ các câu đọc và nhạc gốc, chạy

    python v2/produce.py --music music.wav --out runs/gold

Bản GitHub chỉ có mã nguồn. Chuẩn bị nhạc có quyền sử dụng đủ dài và các câu 0.mp3 đến 9.mp3 trong runs/gold. Chọn --script tap.json và --out runs/tap cho tập mới. Thêm --mix-only để kiểm tra trước khi xuất hình. Với lời công khai có thể thêm --tts-preview vào lệnh produce ở thư mục mới để gửi lời sang Google Translate đọc thử. Phụ thuộc mạng và dịch vụ, dùng bản thu được duyệt trước khi phát hành. Mẫu sử dụng giọng Việt tổng hợp xem thử và nhạc điện tử gốc tạo bằng Sound. Không dùng giọng hoặc nhạc từ TikTok.

## Chọn cảnh cho mỗi câu

| fx | Thời điểm và hành động |
|---|---|
| score | Lật kết quả từng lệnh ngay từ đầu, nhấn câu hỏi khi qua 43% cảnh. |
| clock | Quét cung giờ từ 13% đến 80%, chốt bằng tick. |
| calendar | Sáng lần lượt các tháng có lệnh, đếm ở tâm. |
| chart / risk | Giữ bốn nến đầu, kéo vùng từ điểm vào, hiện nến và đánh dấu thoát. |
| compare | Đặt một thanh lỗ cạnh năm khối lời bằng nhau về tổng độ dài. |
| columns | Dựng nhóm thắng trước nhóm lỗ, dùng cùng mốc 0. |
| equity | Vẽ tổng lũy kế từ 0, số chạy nội suy giữa các lệnh chỉ dùng cho chuyển động. |
| formula / end | So trung bình lời và lỗ, hiện phép tính rồi giữ khi đọc lưu ý. |

Mỗi cảnh là [fx, tiêu đề, lời]. Có thể bỏ hoặc sắp xếp lại cảnh. Mẫu giới hạn 10 tháng khác nhau, 10 kết quả gồm cả +1 và −5. Bốn nến chung, giá vào bằng Close thứ tư. Nhánh lời thoát tại Close thứ năm, nhánh lỗ tại Low thứ chín. Đối chiếu nhãn và lời thủ công khi đổi số. Script JSON do người biên tập hoặc trợ lý soạn từ brief. CLI nhận JSON.

build.py tăng tốc giọng 1,14 lần, cắt lặng, đệm theo frame 30 fps và hạ nhạc theo biên độ giọng. SRT và tô từ ước lượng trong mỗi câu. Xem guide.md cho frame của 22 cue, plan.json cho từng cảnh. Các stem WAV riêng chưa áp dụng hệ số đỉnh cuối cùng của mix. Hình dùng Canvas, chữ thương hiệu tạm. Không có mascot chính thức trong mẫu này.

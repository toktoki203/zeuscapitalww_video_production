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

## V2.1

Đã xem hình lấy mẫu trên toàn bộ hai video. Các mốc là xấp xỉ, bước lấy mẫu 5 giây cho USDJPY và 2 giây cho clip tâm lý. Đây là ghi chú dựng hình, không phải xác minh lợi nhuận hay đánh giá retention.

| Mốc | Hình quan sát | Quyết định dựng |
|---|---|---|
| USDJPY 0–30 s | Lật lịch rồi chuyển sang nến và kết quả | week chỉ sáng các thứ cần quan sát. Sau đó cho thấy giá đã đi thế nào. |
| 45–95 s | Tác giả, tài liệu, cán cân, so sánh đồng tiền | Dữ liệu thực cần kỳ mẫu và nguồn. Bỏ tài liệu trang trí. |
| 105–145 s | Đổi ngày, so cột, cho xem lệnh bất lợi | Giữ cùng đơn vị. Dùng phản ví dụ ngay sau kết quả tổng. |
| 180–225 s | Cột, lịch sử lệnh và phân rã tổng theo năm | Hiện mẫu số và kỳ trước khi diễn giải con số. |
| Mục tiêu 100 đô 0–16 s | Mục tiêu, tài khoản, giá và kỳ vọng | Tách giả định khỏi diễn biến nến. Không biến mong muốn thành dự báo. |
| 18–40 s | Vẫn trên một chart, giá đi ngược và có nhịp bật | Giữ mốc vào, chỉ đổi phần đang được nói tới. |
| 42–65 s | Thêm lệnh, tiền trong tài khoản và cảnh báo thay đổi | ledger chỉ nhận kết quả đã chốt. Phần ký quỹ, vị thế mở cần dữ liệu riêng. |
| 66–87 s | Đối chiếu kết quả và rút bài học | Dành khung kết cho Zeus và một kết luận. |

### Dựng từ gói riêng

    python v2/route.py "Thứ hai và thứ tư khác nhau thế nào?"
    python -m unittest discover -s v2
    python v2/render.py runs/v21
    python v2/produce.py --script v2/branded.json --out runs/v21 --music music.wav

Hai lệnh cuối là hai cách dựng, dùng mix sẵn hoặc phối lại. Gợi ý từ route.py là khung biên tập, cần điền lời và kiểm tra giá. Dùng week với days gồm số 2 tới 6. ledger hiện từng kết quả theo thứ tự. Ví dụ tối giản chạy với hai câu đọc tương ứng

    {"days":[2,4],"trades":[10,-17],"scenes":[["week","Hai ngày quan sát","Ví dụ này chỉ xét thứ hai và thứ tư."],["ledger","Tổng hai lệnh","Lời mười rồi lỗ mười bảy, tổng cộng âm bảy đơn vị."]]}

Mẫu chỉ dùng week, ledger và end có Zeus cho phép 1–10 kết quả nguyên từ −999 tới 999. Các cảnh nến và so sánh vẫn theo ràng buộc mẫu V2. Theo dõi vốn trong lúc lệnh mở chưa được tự động tính. Không dùng mẫu làm backtest.

Để dùng ảnh riêng, đặt 6 PNG gốc vào assets ở thư mục gốc hoặc đặt biến ZEUS_ASSETS trỏ vào 01_MASCOT_TRANSPARENT. Khóa actors gán theo fx, ví dụ {"compare":"Determined_Pose","end":"Hero_ArmsCrossed"}. Tên lấy từ phần sau Zeus_ và trước .png. Thiếu pose đã chọn thì dừng render.

| Pose | Vai phù hợp |
|---|---|
| Pointing_Chart | Chỉ dẫn ở chart sau khi có mốc giá |
| Determined_Pose | Cảnh báo ở risk hoặc compare |
| Hero_ArmsCrossed | Chốt bài ở end |
| Welcome_Wave | Lời chào ngắn ở end |
| Holding_BTC | Loại khỏi social Zeus theo [định hướng kênh](../GUIDELINES.md) |
| Thumbs_Up | Xác nhận bước học ở end, tránh gợi ý mua |

Giữ nguyên khuôn mặt và tỷ lệ. Tối đa hai lần xuất hiện theo hướng dẫn biên tập. Không dùng ảnh mẫu trên TikTok. Bản branded dùng compare và end. Hai cảnh week và ledger được kiểm tra riêng, không chèn lịch thứ vào bài theo tháng.

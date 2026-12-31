---
name: zeus-shorts
description: Turn a short Vietnamese or English trading brief into an original vertical lesson with a voice script, frame cues, animated OHLC chart, subtitles, sound direction and QA. Use for ZeusCapitalww, TikTok, Reels and Shorts.
---

# Từ một câu đến video dọc

Chạy tại gốc repo. Khi chỉ nhận một câu, tự chọn góc kể dễ hiểu nhất, giữ nguyên các điều kiện được nêu. Đọc GUIDELINES.md ở gốc repo để chọn kênh, ngôn ngữ, nguồn asset và kiểm tra trước khi xuất. Mặc định 30–60 giây cho clip thu hút một ý. Nếu người dùng cho thời lượng khác, ưu tiên brief. Đọc reference.md và examples/support.json.

## Biên tập

1. Tóm tắt thành một câu hỏi và một điều người xem có thể tự quan sát. Chọn giữa hai cách mở màn, chẳng hạn đưa thẳng râu nến qua cản hoặc cho thấy hai nến cùng màu khác vị trí đóng. Dùng cách cần ít lời giải thích hơn.
2. Viết hook 0–3s, bối cảnh, bằng chứng, điểm dễ hiểu sai, kết luận có điều kiện. Cắt câu nào chỉ lặp lại tiêu đề. Ví dụ “Râu vượt đỉnh. Thân đóng ở đâu?” Nhắc tên khái niệm sau khi đã cho thấy hình.
3. Mỗi câu có một đối tượng chính. Tách thành hai beat nếu cần trỏ hai nơi. Trong 1–3 giây đầu phải thấy va chạm hoặc thay đổi cốt lõi. Nếu lời dài hãy thêm một diễn biến có ý nghĩa hoặc rút câu.
4. Chọn mẫu bằng studio.py khi khớp hoàn toàn. Đọc lại kết quả và viết lại câu, dữ liệu, cue theo brief cụ thể. Nếu nhiều chủ đề, có số liệu riêng hoặc không có mẫu, tự viết plan.json theo schema mẫu rồi chạy --plan. Không để từ khóa quyết định thay nội dung. Nếu cần kiểu hình mới, triển khai đồng thời trong FX, check(), draw() và kiểm thử. Không dùng nến giả làm bằng chứng kết quả lịch sử.

## Đạo diễn hình

| Khi lời nhắc tới | FX | Thao tác và điểm dừng |
|---|---|---|
| Diễn biến | print | Tăng count, hiện đúng thứ tự. Giữ thân và râu đúng OHLC. |
| Hỗ trợ, kháng cự | zone | Đặt zone=[đáy,đỉnh]. Quét 0,55s rồi nhấn các lần chạm. |
| Quét đỉnh, đáy | wick | side=high hoặc low. Vòng sáng neo cực trị nến cuối. |
| Đóng cửa | close | Chuyển sang mép thân C. Vẽ đường về trái, hiện số. |
| FVG tăng | gap | Sau ba nến đóng, lấy đúng H1 của nến thứ nhất và L3 của nến thứ ba. |
| Tổng hợp | fold | 12 M5 liên tục cùng giờ. Thu 1,05s. Sau đó dùng wick với side=both. |
| So sánh râu và Close | measure | Kẻ ngoặc và đếm chênh lệch theo dữ liệu giá. |
| Kết luận | hold | Giữ bằng chứng đủ đọc. Tránh kéo dài hai cảnh cùng hình. |

Mỗi beat có start/end tính bằng giây, count là số nến đã biết, bars theo [O,H,L,C]. anchor = (thời điểm từ khóa − start)/(end − start), từ 0 tới 0,8. Nếu từ khóa quá muộn, chia lại câu. print bắt đầu từ đầu beat. Mốc trong guide là thời điểm bắt đầu hiệu ứng. Không vẽ trước diễn biến tương lai. Dùng mốc giá cố định giữa các cảnh so sánh. Khi minh họa nến chưa đóng phải có nhãn và dữ liệu tiến triển riêng.

## Âm thanh và bàn giao

Tạo voice.txt trước, đọc thử các thuật ngữ. Ưu tiên Vbee nếu khả dụng. Lấy mốc thật của từng câu và từ nhấn. Cập nhật anchor trong JSON, dùng --timings để căn lại. Phụ đề tô sáng theo tỉ lệ từ chỉ là ước tính. Nếu cần karaoke chính xác, thay bằng WordBoundary thực. guide.md chỉ dẫn SFX. Đặt tick lúc hiện nến, draw khi quét vùng, click khi khoanh, hạ nhạc dưới lời, để câu kết thoáng. Không mặc định mọi cue đều cần âm thanh. Tự phối audio được cấp phép trước khi truyền --audio. Khi thiếu voice, ghi rõ preview không tiếng.

Chạy python test_studio.py, tạo preview, kiểm tra trên khung dọc thu nhỏ và khi tắt tiếng. Đối chiếu OHLC, nội dung nhãn, trục thời gian, số liệu và nguồn. Xem frame trước/trong/sau điểm nhấn, tránh che giá và giao diện TikTok. Dùng ffprobe kiểm tra stream, fps và độ dài. Nghe bản xuất khi có âm thanh. Bàn giao MP4 nếu đã render, plan, guide, SRT, lời, caption ngắn và các giới hạn. Chờ duyệt trước khi đăng.

## V2 · Từ mô tả đến video có tiếng

Khi mô tả nói về thắng nhiều vẫn lỗ, tự soạn một bản JSON dựa trên v2/example.json, giữ ví dụ +1/−5 nếu brief không cho số. Chọn cảnh theo câu hỏi, bỏ clock/calendar khi thời gian không quan trọng. Với tỷ lệ khác, tính lại tiêu đề và lời. Nếu dữ liệu vượt giới hạn mẫu, sửa cả thang đo, cách so sánh và test trước khi chạy. Đừng thay số người dùng bằng ví dụ. Với các mô tả khác, dùng pipeline nến hiện có hoặc viết thêm cảnh phù hợp.

Xem v2/README.md và v2/timeline.md. Tạo thư mục riêng, lấy bản đọc từng câu, chọn nhạc đủ dài, chạy produce.py. So khớp guide.md với cú nhấn trong lời, nghe MP4 và kiểm tra cả ba stem. Ghi rõ giọng thay thế và giới hạn khi chưa có asset được duyệt.

## V2.1 · Lịch, quyết định và nhân vật

Chạy python v2/route.py "mô tả" trước khi viết. Dùng kết quả làm gợi ý, soạn lời và dữ liệu riêng cho tập. Không lấy số trong video mẫu làm bằng chứng. Với bài theo thứ, kiểm tra ngày giao dịch, cỡ mẫu, phiên và phản ví dụ. Với bài tâm lý giữ nguyên chart lúc cập nhật tài khoản, tách lãi lỗ chưa chốt và đã chốt. Chỉ thêm Zeus khi có vùng riêng. Đọc quy ước actors và kiểm tra PNG trong v2/README.md.

## Thumbnail dọc ZeusCapitalww

Khi làm bìa 9:16, đọc thumbnails/README.md và dùng thumbnails/reference.webp làm mẫu phong cách. Căn lại theo vùng an toàn, kiểm tra bằng thumbnails/check.html và xem trước trên nền tảng đích. Giữ nguyên ảnh mẫu đã duyệt.

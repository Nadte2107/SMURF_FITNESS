# Giọng đọc tiếng Việt

Trang tập luyện phát các tệp MP3 có sẵn trong `interface/static/voice-vi`.
Trình duyệt không cần cài thêm giọng đọc. Khi bắt đầu tập, trình duyệt có thể
yêu cầu người dùng cho phép phát âm thanh qua nút Bật giọng đọc.

Các câu được tạo trước bằng gTTS. Khi chạy ứng dụng, các tệp được phục vụ từ
máy chủ ứng dụng và không gửi phản hồi tập luyện tới dịch vụ tạo giọng.

Khi thay đổi các câu phản hồi cố định, có thể tạo lại bộ âm thanh bằng cách
cài gTTS trong môi trường Python của dự án rồi chạy
`python tools/prepare_vi_voice.py`. Bước tạo lại cần kết nối Internet và
gửi các câu hướng dẫn cố định tới dịch vụ của Google. Câu cảnh báo có số đo
thay đổi sử dụng lời nhắc tiếng Việt có sẵn tương ứng.

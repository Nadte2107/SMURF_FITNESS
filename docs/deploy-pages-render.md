# GitHub Pages và Render

GitHub Pages phục vụ giao diện. Render chạy API nhận diện tư thế và đếm bài tập.
Bản trực tuyến dùng camera của trình duyệt. Sau khi người dùng bật camera, các
khung hình được gửi đến API để xử lý trong bộ nhớ. Ứng dụng không ghi video
ra đĩa. Hồ sơ, BMI và lịch sử tập vẫn lưu trong trình duyệt.

## Triển khai

1. Trong Render, tạo Blueprint từ repository `Nadte2107/SMURF_FITNESS`.
   Tệp `render.yaml` tạo một web service Docker dùng gói Free.
2. Sau khi service chạy, sao chép URL HTTPS của Render.
3. Trong GitHub, mở **Settings → Secrets and variables → Actions → Variables**.
   Tạo repository variable `SMURF_BACKEND_URL` bằng URL Render ở bước 2.
4. Mở **Settings → Pages → Build and deployment**, chọn **GitHub Actions**.
5. Chạy workflow **Publish Smurf Fitness to Pages** trong tab Actions hoặc
   đẩy một commit mới lên `main`.
6. Mở `https://nadte2107.github.io/SMURF_FITNESS/`.

Gói Render Free có thể ngủ khi không có truy cập. Lần mở đầu có thể mất khoảng
một phút. Nếu dùng tên miền Pages khác, đặt `PAGES_ORIGINS` của service thành
danh sách origin tương ứng, phân cách bằng dấu phẩy.

## Chạy thử trên máy

Backend trực tuyến

```powershell
python -m pip install -r deployment/requirements.txt
python -m uvicorn deployment.remote_app:app --port 8001
```

Giao diện tĩnh

```powershell
python deployment/build_pages.py --base / --backend http://localhost:8001
python -m http.server 8000 --directory pages-dist
```

Mở `http://localhost:8000`. Với origin khác, đặt `PAGES_ORIGINS` tương ứng.
Bản local cũ vẫn chạy bằng `python main.py`.

## Giới hạn

- Bộ đếm và phiên trên API chỉ tồn tại trong bộ nhớ. Khi service khởi động lại,
  phiên đang tập sẽ mất. Bản mẫu chạy một tiến trình API.
- Tải camera phụ thuộc kết nối và tài nguyên Render. Bản Free phù hợp thử nghiệm.
- Bản Pages dùng Dancing Script cho slogan và tiêu đề chữ ký. Font Best Swashed
  bản cá nhân không được phân phối trong repo hoặc Pages. Có thể dùng bản có
  giấy phép web phù hợp khi đã được cấp phép.

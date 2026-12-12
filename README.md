# Phân tích thống kê CSV

Ứng dụng web upload file CSV, xem bảng dữ liệu, tính thống kê mô tả và vẽ biểu đồ.
Xây dựng bằng ipywidgets, Voilà và pandas; triển khai trên Render.

## Chạy cục bộ

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python build_notebook.py
voila app.ipynb
```

Trên Windows PowerShell, kích hoạt môi trường bằng `.venv\Scripts\activate`.

## Triển khai trên Render

1. Push mã nguồn lên GitHub.
2. Trên Render chọn **New > Blueprint** và chọn repository.
3. Apply `render.yaml` và chờ build hoàn tất.

## Giới hạn

- Tối đa 15 MB, 300.000 dòng, 200 cột mỗi file.
- Dữ liệu chỉ tồn tại trong phiên làm việc, không được lưu trữ.
- Không dùng cho dữ liệu cá nhân hoặc dữ liệu mật.

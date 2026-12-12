# CSV Statistics Dashboard

Ứng dụng thống kê CSV xây dựng bằng ipywidgets, Voilà và triển khai trên Render.

Dữ liệu upload chỉ tồn tại trong phiên hiện tại, không được lưu lại.

## Chạy cục bộ

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python build_notebook.py
voila app.ipynb --no-browser --theme=light --Voila.ip=0.0.0.0 --port=10000
```

Trên Windows PowerShell kích hoạt môi trường bằng `.venv\Scripts\Activate.ps1`.

Mở http://localhost:10000 và upload `sample_data.csv`.

## Triển khai

Đẩy repository lên GitHub, sau đó trên Render chọn New > Blueprint, kết nối repository và Apply.

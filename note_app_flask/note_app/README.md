# 📝 NoteApp – Quản lý ghi chú cá nhân (Flask)

Final project môn Flask – ứng dụng web quản lý ghi chú cá nhân với đầy đủ chức năng: xác thực người dùng, CRUD ghi chú, tìm kiếm/lọc, upload tệp, phân trang và thao tác AJAX.

## 🚀 Tính năng

### Yêu cầu bắt buộc
- ✅ Giao diện đẹp với Bootstrap 5 + custom CSS (gradient, card hover)
- ✅ Đăng ký / Đăng nhập / Đăng xuất (Flask-Login, mật khẩu hash)
- ✅ Thêm / Sửa / Xoá ghi chú
- ✅ Tìm kiếm theo tiêu đề & nội dung, lọc theo danh mục
- ✅ Cơ sở dữ liệu SQLite (Flask-SQLAlchemy)
- ✅ Cấu trúc Flask chuẩn: blueprints (routes), templates, static, models
- ✅ Tính năng nâng cao:
  - 📎 **Upload tệp đính kèm** (ảnh, PDF, docx...)
  - 📄 **Phân trang** (6 ghi chú/trang)
  - ⚡ **AJAX** ghim & xoá ghi chú không reload
  - 🔐 **Phân quyền**: mỗi user chỉ thấy ghi chú của mình
- ✅ CSRF protection (Flask-WTF)

### Tính năng mở rộng (sáng tạo)
- 🎨 Ghi chú nhiều màu (6 màu pastel)
- 📌 Ghim ghi chú lên đầu danh sách
- 🏷️ Phân loại theo 5 danh mục
- 👁️ Trang xem chi tiết ghi chú

## 📁 Cấu trúc dự án

```
note_app/
├── run.py                    # Entry point
├── config.py                 # Cấu hình
├── requirements.txt
├── README.md
├── instance/
│   └── notes.db              # SQLite (tự tạo)
└── app/
    ├── __init__.py           # App factory
    ├── models.py             # User, Note
    ├── forms.py              # WTForms
    ├── routes/
    │   ├── main.py
    │   ├── auth.py           # đăng ký/đăng nhập
    │   └── notes.py          # CRUD + AJAX
    ├── static/
    │   ├── css/style.css
    │   ├── js/app.js
    │   └── uploads/          # tệp đính kèm
    └── templates/
        ├── base.html
        ├── auth/{login,register}.html
        └── notes/{list,form,detail}.html
```

## ⚙️ Cài đặt & chạy

```bash
# 1. Clone & vào thư mục
cd note_app

# 2. Tạo virtualenv
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate

# 3. Cài thư viện
pip install -r requirements.txt

# 4. Chạy server
python run.py
```

Mở trình duyệt tại: **http://127.0.0.1:5000**

## 🧪 Hướng dẫn sử dụng

1. **Đăng ký** tài khoản tại `/auth/register`
2. **Đăng nhập** để vào trang ghi chú
3. Nhấn **"+ Tạo ghi chú"** → nhập tiêu đề, nội dung, chọn danh mục, màu, đính kèm tệp
4. Dùng thanh **tìm kiếm** + bộ lọc danh mục
5. Nhấn icon **ghim** để ghim/bỏ ghim (AJAX)
6. Nhấn **thùng rác** để xoá (AJAX, có xác nhận)

## 📦 Công nghệ
- Python 3.10+ • Flask 3 • Flask-SQLAlchemy • Flask-Login • Flask-WTF
- Bootstrap 5 • Bootstrap Icons • SQLite

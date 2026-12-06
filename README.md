# پروژه TaskFlow API

یک رابط برنامه‌نویسی کاربردی (REST API) برای مدیریت وظایف که با استفاده از Python و FastAPI توسعه داده شده است.

این پروژه با هدف تمرین توسعه Backend، کار با پایگاه داده و پیاده‌سازی عملیات CRUD ساخته شده است.

## قابلیت‌ها

- ثبت‌نام کاربران
- هش‌کردن رمز عبور کاربران با استفاده از Argon2
- ایجاد وظایف جدید
- مشاهده فهرست وظایف
- مشاهده جزئیات هر وظیفه
- ویرایش وظایف با متد PATCH
- حذف وظایف
- اعتبارسنجی اطلاعات با Pydantic
- مدیریت خطاها و پاسخ‌های HTTP
- اتصال به PostgreSQL با SQLAlchemy
- مستندات تعاملی API با Swagger UI

## فناوری‌های استفاده‌شده

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- PyJWT
- Argon2
- Uvicorn

## ساختار پروژه

```text
TASKFLOW-API/
│
├── app/
│   ├── routers/
│   │   ├── tasks.py
│   │   └── users.py
│   │
│   ├── database.py
│   ├── dependencies.py
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── security.py
│
├── .env.example
├── .gitignore
├── create_tables.py
├── requirements.txt
└── test_connection.py
```

## راه‌اندازی پروژه

### ۱. دریافت پروژه

```bash
git clone https://github.com/dorsaqavami2004/TASKFLOW-API.git
```

### ۲. ورود به پوشه پروژه

```bash
cd TASKFLOW-API
```

### ۳. ساخت محیط مجازی

```bash
python -m venv .venv
```

### ۴. فعال‌سازی محیط مجازی در ویندوز

```powershell
.venv\Scripts\activate
```

### ۵. نصب وابستگی‌ها

```bash
pip install -r requirements.txt
```

### ۶. تنظیم پایگاه داده

یک دیتابیس PostgreSQL با نام `taskflow_db` ایجاد کنید و اطلاعات اتصال را در فایل `.env` قرار دهید.

همچنین فایل `.env.example` را برای مشاهده ساختار متغیرهای محیطی بررسی کنید.

### ۷. ایجاد جداول

```bash
python create_tables.py
```

### ۸. اجرای پروژه

```bash
uvicorn app.main:app --reload
```

## مستندات API

پس از اجرای پروژه، مستندات Swagger از آدرس زیر قابل دسترسی است:

http://127.0.0.1:8000/docs

## وضعیت پروژه

نسخه فعلی شامل ثبت‌نام کاربران و عملیات CRUD برای مدیریت وظایف است. احراز هویت کامل با JWT هنوز پیاده‌سازی نشده است.

## توسعه‌دهنده

Dorsa Qavami

GitHub: https://github.com/dorsaqavami2004

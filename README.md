 # AI Image Summarizer (ai-image-summarizer)

پروژه **ai-image-summarizer** یک وب سرویس (API) مبتنی بر **Django**، **Django REST Framework (DRF)** و **FastAPI / OpenRouter LLM** است که شامل دو بخش اصلی می‌باشد:

<p dir="ltr">
1. سیستم احراز هویت (<code>Authentication</code>): ثبت‌نام کاربران، ورود با توکن (Token Authentication) و خروج.<br>
2. مدیریت عکس‌ها (<code>summarizer</code>): ایجاد، مشاهده و مدیریت اطلاعات عکس‌ها همراه با کنترل دسترسی (Permissions) و خلاصه‌سازی تصویر با LLM.
</p>

---

## 🛠 تکنولوژی‌های استفاده شده
- **Python** (نسخه 3.x)
- **Django** & **Django REST Framework (DRF)**
- **FastAPI** & **OpenRouter LLM**
- **Token Authentication** (`rest_framework.authtoken`)
- **SQLite3** (دیتابیس پیش‌فرض پروژه)

---

## 📂 ساختار کلی پروژه (`ai-image-summarizer`)

```text

ai-image-summarizer/
├── Authentication/          # اپلیکیشن مدیریت کاربران و احراز هویت
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── permission.py        # دسترسی‌های سفارشی (IsPhotoOwnerOrAdmin)
│   ├── serializers.py       # RegisterSerializer
│   ├── tests.py
│   └── views.py             # register, logout
├── my_django_project/       # تنظیمات اصلی پروژه
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── summarizer/              # اپلیکیشن مدیریت و خلاصه‌سازی عکس‌ها
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py            # مدل Photo
│   ├── serializers.py       # PhotoSerializer
│   ├── tests.py
│   ├── urls.py              # مسیرهای ViewSet
│   └── views.py             # PhotoViewSet
├── .env
├── .gitignore
├── db.sqlite3
├── main.py
├── manage.py
├── README.md
└── requirements.txt
```

---

## ⚙️ نصب و راه‌اندازی

### 1. کلون کردن یا دانلود پروژه
ابتدا پروژه را در مسیر دلخواه قرار دهید یا با دستور زیر کلون کنید:
```bash
git clone https://github.com/maryam-jafari03/ai-image-summarizer.git
cd ai-image-summarizer
```

### 2. ساخت و فعال‌سازی محیط مجازی (Virtual Environment)
```bash
python -m venv venv
# در ویندوز:
venv\Scripts\activate
# در لینوکس/مک:
source venv/bin/activate
```

### 3. نصب پکیج‌های مورد نیاز
```bash
pip install -r requirements.txt
```

### 4. اجرای مایگریشن‌ها (ساخت دیتابیس)
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. ساخت کاربر ادمین (اختیاری برای پنل ادمین)
```bash
python manage.py createsuperuser
```

### 6. اجرای سرور
```bash
python manage.py runserver
```
' اجرا خواهد شد. http://127.0.0.1:8000/ سرور در آدرس '

### 7. اجرای سرویس خلاصه‌سازی (FastAPI)
در یک ترمینال جداگانه (با فعال بودن venv):
```bash
uvicorn main:app --reload --port 8001

---

## 🔗 مسیرهای API (Endpoints)

### 1. احراز هویت (Authentication)

|  متد  | آدرس (Endpoint) | توضیحات                                       | نیاز به توکن |
|:-----|:----------------|:-----------------------------------------------|:-------------|
| POST | `/register/`    | ثبت‌نام کاربر جدید و دریافت توکن               | خیر          |
| POST | `/login/`       | ورود کاربر و دریافت توکن (`obtain_auth_token`) | خیر          |
| POST | `/logout/`      | خروج کاربر و حذف توکن                          | بله          |

#### نمونه ورودی ثبت‌نام (`POST /register/`):
```json
{
    "username": "example",
    "password": "yourpassword"
}
```

#### نمونه خروجی موفق (`201 Created`):
```json
{
    "message": "User created successfully",
    "user": "example",
    "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

---

### 2. مدیریت عکس‌ها (`summarizer`)
این بخش از `DefaultRouter` استفاده می‌کند و در مسیر `/calculate/` قرار دارد:

| متد         | آدرس                     | توضیحات                                        | دسترسی                |
|:------------|:-------------------------|:-----------------------------------------------|:----------------------|
| `GET`       | `/calculate/photo/`      | لیست تمام عکس‌ها                               | کاربران لاگین کرده    |
| `POST`      | `/calculate/photo/`      | ایجاد عکس جدید (مالک به صورت خودکار ست می‌شود) | کاربران لاگین کرده    |
| `GET`       | `/calculate/photo/<id>/` | جزئیات یک عکس                                  | کاربران لاگین کرده    |
| `PUT/PATCH` | `/calculate/photo/<id>/` | ویرایش عکس                                     | فقط مالک عکس یا ادمین |
| `DELETE`    | `/calculate/photo/<id>/` | حذف عکس                                        | فقط مالک عکس یا ادمین |

### 3. خلاصه‌سازی عکس (FastAPI)
این بخش در فایل `main.py` و روی سرور جداگانه FastAPI (پورت `8001`) اجرا می‌شود:

| متد | آدرس              | توضیحات                         | نیاز به توکن |
|-----|-------------------|---------------------------------|---------------|
| POST | `/make_summarize` | ارسال عکس و دریافت خلاصه از LLM | خیر (فعلاً) |



#### ساختار مدل و فیلدهای عکس (`Photo`):
- `format`: متن (فرمت عکس)
- `size`: عدد صحیح (حجم عکس)
- `dimensions`: عدد صحیح (ابعاد عکس)
- `owner`: (پر می شود 'request.user'فقط خواندنی در سریالایزر - به صورت خودکار از) کلید خارجی به کاربر
- `created_at`: تاریخ و زمان ایجاد (فقط خواندنی)

#### نمونه درخواست ایجاد عکس (`POST /calculate /photo/`):
```json
{
    "format": "JPEG",
    "size": 2048,
    "dimensions": 1080
}
```

---

## 🔐 تنظیمات امنیتی و دسترسی‌ها
- احراز هویت پیش‌فرض پروژه بر اساس **TokenAuthentication** است.
- برای ارسال درخواست‌های محافظت‌ شده، هدر زیر باید در درخواست قرار گیرد:

```text
Authorization: Token <your_token_here>
```

- دسترسی‌های سفارشی `IsPhotoOwnerOrAdmin` تضمین می‌کند که فقط صاحب عکس یا مدیر سیستم بتواند آن را تغییر دهد یا حذف کند.

---

## 👨‍💻 توسعه‌دهنده
- **Maryam Jafari** ([maryjf238@gmail.com])


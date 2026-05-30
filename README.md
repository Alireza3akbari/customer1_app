<div dir="rtl">

# 🏪 سامانه ثبت مشخصات مشتریان

یک اپلیکیشن ساده و کاربردی برای ثبت، مشاهده و ویرایش اطلاعات مشتریان، ساخته‌شده با **Python** و **Streamlit**.

---

## ✨ امکانات

- ➕ ثبت مشتری جدید با شماره ردیف خودکار
- 📋 نمایش لیست تمام مشتریان
- 🖊️ ویرایش اطلاعات مشتریان ثبت‌شده
- 💾 ذخیره خودکار در فایل CSV
- ⬇️ دانلود فایل CSV
- 📅 ثبت خودکار تاریخ و ساعت

---

## 📦 پیش‌نیازها

- Python 3.8 یا بالاتر
- pip

---

## 🚀 نصب و راه‌اندازی

**۱. کلون کردن پروژه:**
```bash
git clone https://github.com/Alireza3akbari/customer1_app.git
cd customer1_app
```

**۲. نصب کتابخانه‌ها:**
```bash
pip install streamlit pandas
```

**۳. اجرای برنامه:**
```bash
python -m streamlit run customer_app.py
```

**۴. باز کردن در مرورگر:**
```
http://localhost:8501
```

---

## 📱 استفاده روی گوشی (شبکه محلی)

**۱. IP کامپیوتر را پیدا کنید:**
```bash
ipconfig   # ویندوز
ifconfig   # مک / لینوکس
```

**۲. برنامه را با آدرس عمومی اجرا کنید:**
```bash
python -m streamlit run customer_app.py --server.address 0.0.0.0
```

**۳. در مرورگر گوشی باز کنید:**
```
http://<IP-کامپیوتر>:8501
```
> ⚠️ گوشی و کامپیوتر باید به یک شبکه WiFi متصل باشند.

---

## 📁 ساختار پروژه

```
customer1_app/
│
├── customer_app.py     # فایل اصلی برنامه
├── README.md           # این فایل
└── csv/
    └── customers.csv   # داده‌های مشتریان (خودکار ساخته می‌شود)
```

---

## 🛠️ تکنولوژی‌های استفاده‌شده

| ابزار | کاربرد |
|---|---|
| Python | زبان برنامه‌نویسی |
| Streamlit | رابط کاربری وب |
| Pandas | مدیریت و ذخیره داده |
| CSV | فرمت ذخیره‌سازی |

---

## 👤 توسعه‌دهنده

**علیرضا اکبری**
🔗 [github.com/Alireza3akbari](https://github.com/Alireza3akbari)

</div>

---
---

# 🏪 Customer Registration System

A simple and practical application for registering, viewing, and editing customer information, built with **Python** and **Streamlit**.

---

## ✨ Features

- ➕ Add new customers with auto-incremented row numbers
- 📋 View the full customer list
- 🖊️ Edit existing customer records
- 💾 Auto-save to CSV file
- ⬇️ Download CSV file
- 📅 Automatic date & time stamping

---

## 📦 Requirements

- Python 3.8+
- pip

---

## 🚀 Installation & Setup

**1. Clone the repository:**
```bash
git clone https://github.com/Alireza3akbari/customer1_app.git
cd customer1_app
```

**2. Install dependencies:**
```bash
pip install streamlit pandas
```

**3. Run the app:**
```bash
python -m streamlit run customer_app.py
```

**4. Open in browser:**
```
http://localhost:8501
```

---

## 📱 Mobile Access (Local Network)

**1. Find your computer's IP address:**
```bash
ipconfig   # Windows
ifconfig   # Mac / Linux
```

**2. Run with public address:**
```bash
python -m streamlit run customer_app.py --server.address 0.0.0.0
```

**3. Open on your phone's browser:**
```
http://<your-computer-IP>:8501
```
> ⚠️ Your phone and computer must be connected to the same WiFi network.

---

## 📁 Project Structure

```
customer1_app/
│
├── customer_app.py     # Main application file
├── README.md           # This file
└── csv/
    └── customers.csv   # Customer data (auto-created)
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web UI framework |
| Pandas | Data management & storage |
| CSV | Data storage format |

---

## 👤 Developer

**Alireza Akbari**
🔗 [github.com/Alireza3akbari](https://github.com/Alireza3akbari)

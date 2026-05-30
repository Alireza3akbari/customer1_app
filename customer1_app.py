import streamlit as st
import pandas as pd
import os
from datetime import datetime

# ─── تنظیمات صفحه ───────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ثبت مشخصات مشتریان",
    page_icon="🏪",
    layout="centered",
)

# ─── استایل سفارشی ──────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;600;700&display=swap');

* { font-family: 'Vazirmatn', sans-serif !important; direction: rtl; }

.stApp { background: linear-gradient(135deg, #0f0c29, #302b63, #24243e); min-height: 100vh; }

h1 { 
    color: #f0c040 !important; 
    text-align: center; 
    font-size: 2rem !important;
    letter-spacing: 1px;
    text-shadow: 0 0 20px rgba(240,192,64,0.4);
}

.block-container { 
    background: rgba(255,255,255,0.05); 
    border-radius: 20px; 
    border: 1px solid rgba(255,255,255,0.1);
    backdrop-filter: blur(10px);
    padding: 2rem !important;
    margin-top: 2rem !important;
}

label { color: #ccc !important; font-size: 0.9rem !important; }

.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: #fff !important;
    font-family: 'Vazirmatn', sans-serif !important;
}

.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #f0c040 !important;
    box-shadow: 0 0 10px rgba(240,192,64,0.3) !important;
}

.stSelectbox > div > div {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: #fff !important;
}

.stButton > button {
    background: linear-gradient(135deg, #f0c040, #e8901a) !important;
    color: #1a1a2e !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.65rem 1.5rem !important;
    width: 100% !important;
    margin-top: 0.5rem !important;
    transition: all 0.3s ease !important;
    cursor: pointer !important;
}

.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(240,192,64,0.4) !important;
}

.success-box {
    background: rgba(0, 200, 100, 0.15);
    border: 1px solid rgba(0, 200, 100, 0.4);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    color: #5effa0;
    text-align: center;
    font-weight: 600;
    margin: 1rem 0;
}

.edit-box {
    background: rgba(64, 160, 240, 0.1);
    border: 1px solid rgba(64, 160, 240, 0.35);
    border-radius: 12px;
    padding: 1rem 1.5rem;
    color: #7dd3fc;
    text-align: center;
    font-weight: 600;
    margin: 1rem 0;
}

.info-box {
    background: rgba(240,192,64,0.1);
    border: 1px solid rgba(240,192,64,0.3);
    border-radius: 12px;
    padding: 0.75rem 1rem;
    color: #f0c040;
    font-size: 0.85rem;
    margin-bottom: 1.5rem;
    text-align: center;
}

.section-title {
    color: #f0c040;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 1.5rem 0 0.5rem;
    border-bottom: 1px solid rgba(240,192,64,0.2);
    padding-bottom: 0.3rem;
}

.edit-title {
    color: #7dd3fc;
    font-size: 1.1rem;
    font-weight: 600;
    margin: 1.5rem 0 0.5rem;
    border-bottom: 1px solid rgba(64,160,240,0.25);
    padding-bottom: 0.3rem;
}

div[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
.stDataFrame { background: rgba(255,255,255,0.05) !important; }
footer { display: none; }
</style>
""", unsafe_allow_html=True)

# ─── مسیر فایل CSV ──────────────────────────────────────────────────────────
CSV_DIR = "csv"
CSV_FILE = os.path.join(CSV_DIR, "customers.csv")
COLUMNS = ["شماره ردیف", "اسم فروشگاه", "نام مدیر فروشگاه", "آدرس فروشگاه", "شماره تماس", "توضیحات", "تاریخ ثبت"]

def load_data():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE, dtype=str)
    return pd.DataFrame(columns=COLUMNS)

def save_data(df):
    os.makedirs(CSV_DIR, exist_ok=True)
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")

def next_row_number(df):
    if df.empty:
        return 1
    return int(df["شماره ردیف"].max()) + 1

# ─── مقداردهی session_state ──────────────────────────────────────────────────
if "edit_mode" not in st.session_state:
    st.session_state.edit_mode = False
if "edit_index" not in st.session_state:
    st.session_state.edit_index = None

# ─── عنوان ───────────────────────────────────────────────────────────────────
st.markdown("# 🏪 ثبت مشخصات مشتریان")

df = load_data()
row_num = next_row_number(df)

st.markdown(
    f'<div class="info-box">📋 تعداد مشتریان ثبت‌شده: <strong>{len(df)}</strong>'
    + (f' | شماره ردیف بعدی: <strong>{row_num}</strong>' if not st.session_state.edit_mode else ' | 🖊️ حالت ویرایش فعال است')
    + '</div>',
    unsafe_allow_html=True
)

# ════════════════════════════════════════════════════════════════════════════
# بخش ۱: فرم ثبت مشتری جدید
# ════════════════════════════════════════════════════════════════════════════
if not st.session_state.edit_mode:
    st.markdown('<div class="section-title">📝 اطلاعات مشتری جدید</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        store_name = st.text_input("🏬 اسم فروشگاه", placeholder="مثال: فروشگاه نور", key="new_store")
    with col2:
        manager_name = st.text_input("👤 نام مدیر فروشگاه", placeholder="مثال: علی محمدی", key="new_manager")

    address = st.text_input("📍 آدرس فروشگاه", placeholder="مثال: تهران، خیابان ولیعصر، پلاک ۱۲", key="new_address")
    phone = st.text_input("📞 شماره تماس", placeholder="مثال: 09121234567", key="new_phone")
    notes = st.text_area("📝 توضیحات", placeholder="هرگونه توضیح اضافه...", height=100, key="new_notes")

    if st.button("✅ ثبت مشتری"):
        if not store_name.strip():
            st.error("⚠️ لطفاً اسم فروشگاه را وارد کنید.")
        elif not manager_name.strip():
            st.error("⚠️ لطفاً نام مدیر فروشگاه را وارد کنید.")
        elif not phone.strip():
            st.error("⚠️ لطفاً شماره تماس را وارد کنید.")
        else:
            new_row = {
                "شماره ردیف": row_num,
                "اسم فروشگاه": store_name.strip(),
                "نام مدیر فروشگاه": manager_name.strip(),
                "آدرس فروشگاه": address.strip(),
                "شماره تماس": phone.strip(),
                "توضیحات": notes.strip(),
                "تاریخ ثبت": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
            df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
            save_data(df)
            st.markdown(f'<div class="success-box">✅ مشتری با شماره ردیف <strong>{row_num}</strong> با موفقیت ثبت شد!</div>', unsafe_allow_html=True)
            st.balloons()
            st.rerun()

# ════════════════════════════════════════════════════════════════════════════
# بخش ۲: فرم ویرایش
# ════════════════════════════════════════════════════════════════════════════
else:
    idx = st.session_state.edit_index
    row = df.loc[idx]

    st.markdown('<div class="edit-title">🖊️ ویرایش اطلاعات مشتری</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        e_store = st.text_input("🏬 اسم فروشگاه", value=str(row["اسم فروشگاه"]), key="e_store")
    with col2:
        e_manager = st.text_input("👤 نام مدیر فروشگاه", value=str(row["نام مدیر فروشگاه"]), key="e_manager")

    e_address = st.text_input("📍 آدرس فروشگاه", value=str(row["آدرس فروشگاه"]), key="e_address")
    e_phone = st.text_input("📞 شماره تماس", value=str(row["شماره تماس"]), key="e_phone")
    e_notes = st.text_area("📝 توضیحات", value=str(row["توضیحات"]) if str(row["توضیحات"]) != "nan" else "", height=100, key="e_notes")

    col_save, col_cancel = st.columns(2)
    with col_save:
        if st.button("💾 ذخیره تغییرات"):
            if not e_store.strip():
                st.error("⚠️ اسم فروشگاه نمی‌تواند خالی باشد.")
            elif not e_manager.strip():
                st.error("⚠️ نام مدیر نمی‌تواند خالی باشد.")
            elif not e_phone.strip():
                st.error("⚠️ شماره تماس نمی‌تواند خالی باشد.")
            else:
                df.at[idx, "اسم فروشگاه"] = e_store.strip()
                df.at[idx, "نام مدیر فروشگاه"] = e_manager.strip()
                df.at[idx, "آدرس فروشگاه"] = e_address.strip()
                df.at[idx, "شماره تماس"] = e_phone.strip()
                df.at[idx, "توضیحات"] = e_notes.strip()
                df.at[idx, "تاریخ ثبت"] = datetime.now().strftime("%Y-%m-%d %H:%M") + " (ویرایش)"
                save_data(df)
                st.session_state.edit_mode = False
                st.session_state.edit_index = None
                st.markdown('<div class="edit-box">✅ اطلاعات با موفقیت ویرایش شد!</div>', unsafe_allow_html=True)
                st.rerun()

    with col_cancel:
        if st.button("❌ انصراف"):
            st.session_state.edit_mode = False
            st.session_state.edit_index = None
            st.rerun()

# ════════════════════════════════════════════════════════════════════════════
# بخش ۳: لیست مشتریان
# ════════════════════════════════════════════════════════════════════════════
if not df.empty:
    st.markdown('<div class="section-title">📊 لیست مشتریان ثبت‌شده</div>', unsafe_allow_html=True)
    st.markdown(
    '<div style="direction:rtl;">' + 
    df.to_html(index=False, border=0) + 
    '</div>',
    unsafe_allow_html=True
)

    # ─── انتخاب ردیف برای ویرایش ────────────────────────────────────────────
    st.markdown('<div class="edit-title">🖊️ ویرایش یک مشتری</div>', unsafe_allow_html=True)

    row_options = {
        f"ردیف {int(r['شماره ردیف'])} — {r['اسم فروشگاه']}": i
        for i, r in df.iterrows()
    }

    selected_label = st.selectbox(
        "مشتری موردنظر را انتخاب کنید:",
        options=list(row_options.keys()),
        key="select_edit"
    )

    if st.button("🖊️ ویرایش مشتری انتخابی"):
        st.session_state.edit_index = row_options[selected_label]
        st.session_state.edit_mode = True
        st.rerun()

    # ─── دانلود CSV ──────────────────────────────────────────────────────────
    csv_data = df.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
    st.download_button(
        label="⬇️ دانلود فایل CSV",
        data=csv_data,
        file_name="customers.csv",
        mime="text/csv",
    )
else:
    st.markdown(
        '<div style="text-align:center; color:#888; padding:2rem;">هنوز هیچ مشتری ثبت نشده است.</div>',
        unsafe_allow_html=True
    )

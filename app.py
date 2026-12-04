important os
important htm1
from datetime import datetime
import arabic_reshaper
from bidi.algorithm import get_display
from fpdf import FPDF
import numpy as np
import pandas as pd
import streamlit as st


# ---------------------------------------------------------
# 1. إعدادات الصفحة والتصميم الطبي
# ---------------------------------------------------------
st.set_page_config(
    page_title="Smart Hospital System",
    page_icon=":material/local_hospital:",
    layout="wide",
    initial_sidebar_state="expanded"
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False
    def apply_custom_css():
    if st.session_state.dark_mode:
        bg_color = "#0E1117"
        card_bg = "#1A2234"
        text_color = "#F0F4F8"
        border_color = "#2B3B55"
        accent_blue = "#3B82F6"
        input_bg = "#111A2B"
        muted = "#9DB2CE"
    else:
        bg_color = "#F4F8FB"
        card_bg = "#FFFFFF"
        text_color = "#0F2942"
        border_color = "#D0E2F2"
        accent_blue = "#0066CC"
        input_bg = "#FFFFFF"
        muted = "#64748B"

    st.markdown(f"""
    <style>
    .stApp {{ background-color: {bg_color}; color: {text_color}; }}
    .medical-card {{
        background-color: {card_bg};
        border: 1px solid {border_color};
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 15px;
    }}
    </style>
    """, unsafe_allow_html=True)
    # ---------------------------------------------------------
# 2. تجهيز البيانات - المرضى و الادوية
# ---------------------------------------------------------
def get_arabic_text(text):
    reshaped = arabic_reshaper.reshape(str(text))
    return get_display(reshaped)

if "patients" not in st.session_state:
    st.session_state.patients = []

if "medicines" not in st.session_state:
    st.session_state.medicines = [
        {"name": "Paracetamol", "price": 25, "stock": 100},
        {"name": "Amoxicillin", "price": 45, "stock": 50},
        {"name": "Ibuprofen", "price": 30, "stock": 80},
    ]

if "last_discharge" not in st.session_state:
    st.session_state.last_discharge = None
# ---------------------------------------------------------
# 3. القايمة الجانبية و العنوان
# ---------------------------------------------------------
apply_custom_css()

with st.sidebar:
    st.title("🏥 Smart Hospital")
    st.write("نظام المستشفى الذكي")
    if st.button("🌙 / ☀️ تبديل الوضع الليلي"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

    menu = st.radio(
        "اختر الصفحة:",
        ["🏠 الرئيسية", "➕ إضافة مريض", "💊 الصيدلية", "📄 خروج مريض"]
    )

st.title("Smart Hospital System")
st.markdown('<div class="medical-card">أهلاً بيك في نظام المستشفى الذكي - لإدارة المرضى و الأدوية و تقارير الخروج</div>', unsafe_allow_html=True)
# ---------------------------------------------------------
# 4. الصفحة الرئيسية - لوحة الاحصائيات
# ---------------------------------------------------------
if menu == "🏠 الرئيسية":
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f'<div class="medical-card"><h3>👥 المرضى</h3><h2>{len(st.session_state.patients)}</h2></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="medical-card"><h3>💊 الأدوية</h3><h2>{len(st.session_state.medicines)}</h2></div>', unsafe_allow_html=True)
    with col3:
        total_stock = sum(m["stock"] for m in st.session_state.medicines)
        st.markdown(f'<div class="medical-card"><h3>📦 المخزون</h3><h2>{total_stock}</h2></div>', unsafe_allow_html=True)

    st.subheader("قائمة المرضى الحاليين")
    if len(st.session_state.patients) == 0:
        st.info("لا يوجد مرضى حالياً - أضف أول مريض من القايمة")
    else:
        st.dataframe(st.session_state.patients)
        # ---------------------------------------------------------
# 5. إضافة مريض جديد
# ---------------------------------------------------------
if menu == "➕ إضافة مريض":
    st.subheader("➕ إضافة مريض جديد")
    with st.form("add_patient_form"):
        p_name = st.text_input("اسم المريض")
        p_age = st.number_input("العمر", min_value=0, max_value=120, value=25)
        p_phone = st.text_input("رقم التليفون")
        p_disease = st.text_input("التشخيص / المرض")
        p_room = st.text_input("رقم الغرفة", value="101")
        submit = st.form_submit_button("💾 حفظ المريض")

        if submit:
            if p_name == "":
                st.error("من فضلك اكتب اسم المريض الأول")
            else:
                new_patient = {
                    "الاسم": p_name,
                    "العمر": p_age,
                    "التليفون": p_phone,
                    "التشخيص": p_disease,
                    "الغرفة": p_room,
                }
                st.session_state.patients.append(new_patient)
                st.success(f"تم إضافة المريض {p_name} بنجاح ✅")
                st.balloons()
                # ---------------------------------------------------------
# 6. الصيدلية - عرض الأدوية و الشراء
# ---------------------------------------------------------
if menu == "💊 الصيدلية":
    st.subheader("💊 الصيدلية")
    st.write("الأدوية المتوفرة في المستشفى:")

    for med in st.session_state.medicines:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f'<div class="medical-card"><b>{med["name"]}</b> - السعر: {med["price"]} جنيه - المتوفر: {med["stock"]}</div>', unsafe_allow_html=True)
        with col2:
            if st.button(f"شراء {med['name']}", key=f"buy_{med['name']}"):
                if med["stock"] > 0:
                    med["stock"] -= 1
                    st.success(f"تم شراء {med['name']} ✅")
                    st.rerun()
                else:
                    st.error("الدواء خلص من المخزون!")
                
        

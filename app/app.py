import streamlit as st
import pandas as pd
import joblib
import numpy as np

@st.cache_resource
def load_models():
    model = joblib.load('models/best_xgboost_model.pkl')
    le_country = joblib.load('models/le_country.pkl')
    le_edlevel = joblib.load('models/le_edlevel.pkl')
    le_dev = joblib.load('models/le_dev.pkl')
    le_org = joblib.load('models/le_org.pkl')
    top_langs = joblib.load('models/top_langs.pkl')
    return model, le_country, le_edlevel, le_dev, le_org, top_langs

model, le_country, le_edlevel, le_dev, le_org, top_langs = load_models()

st.title("💻 Dự đoán mức lương Nhân sự IT (Full Features)")
st.write("Ứng dụng Khai phá dữ liệu với mô hình XGBoost. Người dùng có thể tùy chọn nhiều ngôn ngữ lập trình.")

st.sidebar.header("Nhập thông tin của bạn:")

country_input = st.sidebar.selectbox("Quốc gia", le_country.classes_)
ed_level_input = st.sidebar.selectbox("Trình độ học vấn", le_edlevel.classes_)
dev_input = st.sidebar.selectbox("Vị trí công việc", le_dev.classes_)
org_input = st.sidebar.selectbox("Quy mô công ty", le_org.classes_)
years_code = st.sidebar.number_input("Số năm kinh nghiệm code", min_value=0.0, max_value=50.0, value=3.0, step=0.5)

# --- CẬP NHẬT MỚI: Thanh chọn nhiều ngôn ngữ ---
selected_langs = st.sidebar.multiselect("Ngôn ngữ lập trình đã làm việc (Có thể chọn nhiều)", top_langs)

year_predict = st.sidebar.selectbox("Dự đoán cho năm", [2022, 2023, 2024, 2025, 2026, 2027, 2028])

if st.sidebar.button("Dự đoán lương"):
    base_year = year_predict
    inflation_multiplier = 1.0
    if year_predict > 2024:
        base_year = 2024
        inflation_multiplier = (1.035) ** (year_predict - 2024)
        
    country_encoded = le_country.transform([country_input])[0]
    ed_level_encoded = le_edlevel.transform([ed_level_input])[0]
    dev_encoded = le_dev.transform([dev_input])[0]
    org_encoded = le_org.transform([org_input])[0]
    
    # Tạo mảng 1/0 cho các ngôn ngữ được chọn
    lang_inputs = [1 if lang in selected_langs else 0 for lang in top_langs]
    
    # Đưa vào AI dự đoán
    features = [country_encoded, ed_level_encoded, years_code, base_year, dev_encoded, org_encoded] + lang_inputs
    X_input = np.array([features])
    
    base_salary = model.predict(X_input)[0]
    final_salary = base_salary * inflation_multiplier
    
    st.success(f"💰 Mức lương dự đoán: **${final_salary:,.2f} / năm**")
    if year_predict > 2024:
        st.info(f"📈 Lưu ý: Mức lương này đã tính thêm lạm phát/tăng trưởng ước tính 3.5%/năm.")
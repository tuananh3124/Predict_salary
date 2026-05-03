import pandas as pd
import joblib
import os
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

def train_model():
    print("⏳ Đang tải dữ liệu đã làm sạch...")
    df = pd.read_csv('data/processed/clean_survey_data.csv')
    os.makedirs('models', exist_ok=True)

    print("⏳ Đang mã hóa dữ liệu (Label Encoding)...")
    le_country = LabelEncoder()
    df['Country'] = le_country.fit_transform(df['Country'])
    le_edlevel = LabelEncoder()
    df['EdLevel'] = le_edlevel.fit_transform(df['EdLevel'].astype(str))
    le_dev = LabelEncoder()
    df['DevType'] = le_dev.fit_transform(df['DevType'].astype(str))
    le_org = LabelEncoder()
    df['OrgSize'] = le_org.fit_transform(df['OrgSize'].astype(str))

    joblib.dump(le_country, 'models/le_country.pkl')
    joblib.dump(le_edlevel, 'models/le_edlevel.pkl')
    joblib.dump(le_dev, 'models/le_dev.pkl')
    joblib.dump(le_org, 'models/le_org.pkl')

    # --- CẬP NHẬT MỚI: Lấy danh sách cột ngôn ngữ ---
    top_langs = ['JavaScript', 'HTML/CSS', 'Python', 'SQL', 'Java', 'C#', 'C++', 'PHP', 'C', 'Go', 'Rust', 'Ruby', 'Swift', 'Kotlin', 'TypeScript']
    lang_cols = [f'Lang_{lang}' for lang in top_langs]
    joblib.dump(top_langs, 'models/top_langs.pkl') # Lưu danh sách này cho web dùng

    print("⏳ Đang chia tập dữ liệu...")
    feature_cols = ['Country', 'EdLevel', 'YearsCodePro', 'SurveyYear', 'DevType', 'OrgSize'] + lang_cols
    X = df[feature_cols]
    y = df['ConvertedCompYearly']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    print("🤖 Đang huấn luyện mô hình XGBoost (Sẽ hơi lâu hơn một chút vì số lượng cột tăng)...")
    model = XGBRegressor(n_estimators=150, learning_rate=0.1, max_depth=6, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    r2 = r2_score(y_test, y_pred)

    print(f"\n✅ R-Squared (Độ chính xác): {r2:.3f} | RMSE: ${rmse:,.2f}\n")

    joblib.dump(model, 'models/best_xgboost_model.pkl')
    print("🎉 THÀNH CÔNG: Đã lưu mô hình mới!")

if __name__ == "__main__":
    train_model()
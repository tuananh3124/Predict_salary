import pandas as pd
import os

def load_and_integrate_data():
    print("⏳ Đang đọc và gộp dữ liệu từ thư mục data/raw/ ...")
    years = [2020, 2021, 2022, 2023, 2024]
    all_data = []
    cols_to_keep = ['Country', 'EdLevel', 'YearsCodePro', 'Employment', 'ConvertedCompYearly', 'DevType', 'OrgSize', 'LanguageHaveWorkedWith']
    
    for year in years:
        file_path = f"data/raw/{year} - survey_results_public.csv"
        if os.path.exists(file_path):
            print(f"  -> Đang xử lý file năm {year}...")
            try:
                df = pd.read_csv(file_path, low_memory=False)
                if 'ConvertedComp' in df.columns and 'ConvertedCompYearly' not in df.columns:
                    df = df.rename(columns={'ConvertedComp': 'ConvertedCompYearly'})
                available_cols = [col for col in cols_to_keep if col in df.columns]
                df = df[available_cols].copy()
                df['SurveyYear'] = year
                all_data.append(df)
            except Exception as e:
                print(f"  ❌ Lỗi khi đọc file {year}: {e}")
                
    if len(all_data) == 0: return None
    return pd.concat(all_data, ignore_index=True)

def clean_data(df):
    print("⏳ Đang làm sạch dữ liệu và tách các Ngôn ngữ lập trình...")
    if df is None or 'ConvertedCompYearly' not in df.columns: return df
        
    df = df.dropna(subset=['ConvertedCompYearly'])
    df = df[(df['ConvertedCompYearly'] >= 10000) & (df['ConvertedCompYearly'] <= 250000)]
    df = df.dropna(subset=['Country', 'EdLevel', 'YearsCodePro', 'DevType', 'OrgSize', 'LanguageHaveWorkedWith'])
    
    country_counts = df['Country'].value_counts()
    countries_to_keep = country_counts[country_counts >= 100].index
    df['Country'] = df['Country'].apply(lambda x: x if x in countries_to_keep else 'Others')
    
    def clean_experience(x):
        if str(x) == 'More than 50 years': return 50.0
        if str(x) == 'Less than 1 year': return 0.5
        try: return float(x)
        except: return None
            
    df['YearsCodePro'] = df['YearsCodePro'].apply(clean_experience)
    df = df.dropna(subset=['YearsCodePro']) 
    df['DevType'] = df['DevType'].str.split(';').str[0]
    
    # --- CẬP NHẬT MỚI: Xử lý danh sách ngôn ngữ ---
    # Top 15 ngôn ngữ ảnh hưởng tới lương nhiều nhất / phổ biến nhất
    top_langs = ['JavaScript', 'HTML/CSS', 'Python', 'SQL', 'Java', 'C#', 'C++', 'PHP', 'C', 'Go', 'Rust', 'Ruby', 'Swift', 'Kotlin', 'TypeScript']
    
    def check_lang(row_langs, target_lang):
        if pd.isna(row_langs): return 0
        lang_list = str(row_langs).split(';')
        return 1 if target_lang in lang_list else 0

    for lang in top_langs:
        df[f'Lang_{lang}'] = df['LanguageHaveWorkedWith'].apply(lambda x: check_lang(x, lang))
    
    print(f"✅ Làm sạch xong! Số dòng để huấn luyện: {len(df):,}")
    return df

if __name__ == "__main__":
    raw_df = load_and_integrate_data()
    if raw_df is not None:
        clean_df = clean_data(raw_df)
        os.makedirs('data/processed', exist_ok=True)
        clean_df.to_csv('data/processed/clean_survey_data.csv', index=False)
        print("🎉 THÀNH CÔNG: Đã lưu file!")
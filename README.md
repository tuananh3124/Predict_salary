# 💻 Dự án Khai phá Dữ liệu Dự đoán Lương IT (Stack Overflow 2020-2024)

## 📝 1. Giới thiệu
Dự án sử dụng dữ liệu khảo sát lập trình viên hàng năm của **Stack Overflow** từ năm 2020 đến 2024 để xây dựng mô hình học máy dự đoán mức lương hàng năm của nhân sự IT trên toàn cầu. 
* **Mục tiêu:** Giúp lập trình viên đánh giá giá trị bản thân và hỗ trợ nhà tuyển dụng đưa ra mức đãi ngộ phù hợp dựa trên dữ liệu thực tế.

## 🏗️ 2. Kiến trúc Dự án
Dự án tuân thủ quy trình chuẩn **CRISP-DM** (Cross-Industry Standard Process for Data Mining):
1. **Business Understanding:** Xác định các yếu tố ảnh hưởng tới lương (Kinh nghiệm, Quốc gia, Công nghệ).
2. **Data Understanding:** Khám phá dữ liệu thô từ hơn 370,000 bản ghi toàn cầu.
3. **Data Preparation:** Làm sạch dữ liệu, xử lý Outlier, Feature Engineering (Trích xuất Top 15 ngôn ngữ, xử lý Vị trí công việc).
4. **Modeling:** Huấn luyện mô hình hồi quy với thuật toán **XGBoost**.
5. **Evaluation:** Đánh giá hiệu suất bằng các chỉ số R-Squared, MAE, RMSE.
6. **Deployment:** Triển khai ứng dụng Web tương tác bằng thư viện **Streamlit**.

## 📂 3. Cấu trúc thư mục
```plaintext
IT_Salary_Prediction_Project/
├── app/
│   └── app.py                  # Giao diện Web Streamlit (AI & Dashboard)
├── data/
│   ├── raw/                    # 5 file CSV gốc tải từ Stack Overflow
│   └── processed/              # Dữ liệu sạch sau khi tiền xử lý
├── models/
│   ├── best_xgboost_model.pkl  # Bộ não AI đã huấn luyện xong
│   ├── le_country.pkl          # Bộ mã hóa danh mục Quốc gia
│   ├── top_langs.pkl           # Danh sách 15 ngôn ngữ lập trình chọn lọc
│   └── ...                     # Các bộ mã hóa (DevType, EdLevel...)
├── notebooks/
│   ├── 01-data-exploration.ipynb   # Vẽ sơ đồ & Khám phá dữ liệu (EDA)
│   └── 02-model-evaluation.ipynb  # Chạy các thước đo đánh giá mô hình
├── src/
│   ├── data_preprocessing.py   # Code làm sạch dữ liệu tự động
│   └── model_training.py       # Code huấn luyện Machine Learning
├── requirements.txt            # Danh sách thư viện cần cài đặt
└── README.md                   # Tài liệu hướng dẫn dự án
```

## 🚀 4. Quy trình thực hiện (Local)

### Bước 1: Tải mã nguồn
```bash
git clone https://github.com/tuananh3124/Predict_salary
cd IT_Salary_Prediction_Project
```

### Bước 2: Cài đặt thư viện
```bash
pip install -r requirements.txt
```

### Bước 3: Tiền xử lý & Huấn luyện
1. **Làm sạch dữ liệu:**
   ```bash
   python src/data_preprocessing.py
   ```
2. **Huấn luyện AI:**
   ```bash
   python src/model_training.py
   ```

### Bước 4: Khởi chạy Web
```bash
python -m streamlit run app/app.py
```

## 🤖 5. Thuật toán sử dụng
Mô hình sử dụng **XGBoost Regressor** (eXtreme Gradient Boosting).
* **Ưu điểm:** Xử lý tốt dữ liệu dạng bảng, bắt được các quy luật phi tuyến tính phức tạp giữa số năm kinh nghiệm và mức lương.
* **Kỹ thuật nâng cao:** * **One-Hot Encoding:** Áp dụng cho Top 15 ngôn ngữ lập trình phổ biến nhất.
  * **Inflation Logic:** Kết hợp AI với công thức tăng trưởng kinh tế (3.5%/năm) để dự báo lương tương lai (2025-2028).

## 📊 6. Một số kết quả
Dựa trên tập dữ liệu huấn luyện thực tế:
* **R-Squared (Độ chính xác):** ~56.5% (Giải thích được hơn 50% sự biến động lương toàn cầu).
* **MAE (Sai số tuyệt đối):** ~$24,000 USD/năm (Hợp lý cho dải lương IT quốc tế từ $100k - $250k).
* **Phát hiện quan trọng:** Quốc gia, Vị trí công việc và Ngôn ngữ lập trình là 3 biến số ảnh hưởng mạnh nhất tới thu nhập.

## 🌐 7. Demo Web
Ứng dụng cung cấp giao diện chia làm 2 khu vực chính:
* **Tab AI Dự đoán:** Nhập Quốc gia, Kinh nghiệm, Bằng cấp, Vị trí và Ngôn ngữ để nhận kết quả lương dự kiến tức thì.
* **Tab Dashboard (OLAP):** Hiển thị các biểu đồ trực quan về phân bố lương theo quốc gia, quy mô công ty và thâm niên làm việc.
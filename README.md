Dưới đây là nội dung file README.md hoàn chỉnh, được thiết kế chuyên nghiệp để bạn có thể đưa lên GitHub hoặc đính kèm vào báo cáo bài tập lớn. Nội dung này tổng hợp lại toàn bộ quá trình chúng ta đã thực hiện từ đầu đến giờ.

💻 Dự án Khai phá Dữ liệu Dự đoán Lương IT (Stack Overflow 2020-2024)
📝 1. Giới thiệu
Dự án này sử dụng dữ liệu khảo sát lập trình viên hàng năm của Stack Overflow từ năm 2020 đến 2024 để xây dựng mô hình học máy dự đoán mức lương hàng năm của nhân sự ngành IT trên toàn cầu. Mục tiêu là giúp các lập trình viên đánh giá giá trị bản thân và hỗ trợ nhà tuyển dụng đưa ra mức đãi ngộ phù hợp dựa trên dữ liệu thực tế.

🏗️ 2. Kiến trúc Dự án
Dự án được xây dựng dựa trên quy trình chuẩn CRISP-DM (Cross-Industry Standard Process for Data Mining):

Business Understanding: Xác định các yếu tố ảnh hưởng tới lương (Kinh nghiệm, Quốc gia, Công nghệ).

Data Understanding: Khám phá dữ liệu thô từ hơn 370,000 bản ghi.

Data Preparation: Làm sạch dữ liệu, xử lý Outlier, Feature Engineering (Trích xuất Top 15 ngôn ngữ, xử lý Vị trí công việc).

Modeling: Huấn luyện mô hình hồi quy XGBoost.

Evaluation: Đánh giá bằng các chỉ số R-Squared, MAE, RMSE.

Deployment: Triển khai giao diện Web tương tác bằng Streamlit.

📂 3. Cấu trúc thư mục
Plaintext
IT_Salary_Prediction_Project/
│
├── app/
│   └── app.py                  # Mã nguồn giao diện Web Streamlit
│
├── data/
│   ├── raw/                    # Chứa 5 file CSV gốc (2020-2024)
│   └── processed/              # File clean_survey_data.csv sau khi làm sạch
│
├── models/
│   ├── best_xgboost_model.pkl  # Mô hình AI đã huấn luyện
│   ├── le_country.pkl          # Bộ mã hóa tên quốc gia
│   ├── top_langs.pkl           # Danh sách ngôn ngữ được chọn lọc
│   └── ...                     # Các bộ mã hóa khác (DevType, EdLevel...)
│
├── src/
│   ├── data_preprocessing.py   # Code xử lý và làm sạch dữ liệu (ETL)
│   ├── model_training.py       # Code huấn luyện mô hình Machine Learning
│   └── __init__.py
│
├── requirements.txt            # Danh sách thư viện cần cài đặt
└── README.md                   # Tài liệu hướng dẫn dự án
🚀 4. Quy trình thực hiện (Chạy dự án tại Local)
Bước 1: Tải mã nguồn từ GitHub
Mở Terminal và gõ lệnh:

Bash
git clone https://github.com/your-username/IT_Salary_Prediction_Project.git
cd IT_Salary_Prediction_Project
Bước 2: Cài đặt môi trường
Đảm bảo bạn đã cài Python (phiên bản 3.9 trở lên). Chạy lệnh cài thư viện:

Bash
pip install -r requirements.txt
Bước 3: Chuẩn bị dữ liệu
Tải các file khảo sát của Stack Overflow và bỏ vào thư mục data/raw/ với định dạng tên file: 2020 - survey_results_public.csv, 2021 - survey...

Bước 4: Chạy đường ống xử lý (Pipeline)
Làm sạch dữ liệu:

Bash
python src/data_preprocessing.py
Huấn luyện AI:

Bash
python src/model_training.py
Bước 5: Khởi chạy ứng dụng Web
Bash
python -m streamlit run app/app.py
🤖 5. Thuật toán sử dụng
Dự án sử dụng thuật toán XGBoost (eXtreme Gradient Boosting) phiên bản Regressor.

Lý do chọn: Hiệu năng cao nhất cho dữ liệu dạng bảng, khả năng bắt được các mối quan hệ phi tuyến tính phức tạp giữa kinh nghiệm và lương.

Kỹ thuật nâng cao: * One-Hot Encoding: Cho Top 15 ngôn ngữ phổ biến nhất.

Inflation Logic: Kết hợp AI với công thức tăng trưởng kinh tế (3.5%/năm) để dự đoán lương cho các năm tương lai (2025-2028).

📊 6. Một số kết quả
Dựa trên dữ liệu huấn luyện từ 164,770 bản ghi sạch:

R-Squared (Độ chính xác): ~56.5% (Giải thích được phần lớn sự biến thiên của lương thực tế).

MAE (Sai số trung bình): ~$24,000 USD/năm (Hợp lý cho thị trường IT toàn cầu).

Yếu tố ảnh hưởng lớn nhất: Quốc gia (Country), Vị trí (DevType) và Số năm kinh nghiệm (YearsCodePro).

🌐 7. Demo Web
Giao diện Web cung cấp các tính năng:

Sidebar: Chọn Quốc gia, Bằng cấp, Vị trí làm việc, và Số năm kinh nghiệm.

Multi-select: Chọn danh sách các ngôn ngữ lập trình bạn thông thạo.

Dự đoán tương lai: Cho phép xem xu hướng lương tới năm 2028.

OLAP Dashboard: Biểu đồ trực quan hóa mức lương trung bình qua các năm khảo sát.
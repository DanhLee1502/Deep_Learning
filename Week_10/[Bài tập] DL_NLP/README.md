**Biểu diễn văn bản với TF-IDF:** Tính toán thủ công tần suất từ (TF), nghịch đảo tần suất tài liệu (IDF), ma trận TF-IDF và đánh giá độ tương đồng cosine giữa các tài liệu.

**Mô hình Auto-Encoder:** Biểu diễn từ bằng vector One-hot, thực hiện phép nhân ma trận qua tầng mã hóa (Encoder) để thu được vector đặc trưng ẩn và tầng giải mã (Decoder) để tái tạo lại vector đầu vào.

**Xác định ngữ cảnh (Context Window):** Trích xuất các cặp từ mục tiêu (Target) và từ ngữ cảnh (Context) từ kho ngữ liệu với các kích thước cửa sổ khác nhau ($k = 1$ và $k = 2$).

**Mô hình Word2Vec (Skip-gram & CBOW):** Thiết kế sơ đồ kiến trúc mạng, xác định kích thước ma trận trọng số, biểu diễn dữ liệu dạng One-hot và phân tích cơ chế dự đoán từ ngữ cảnh (Skip-gram) cũng như tổng hợp trung bình vector ngữ cảnh để dự đoán từ mục tiêu (CBOW).

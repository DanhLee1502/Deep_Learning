**RNN cho phân lớp văn bản nhị phân (Many-to-One):** Biểu diễn từ vựng bằng vector One-hot, thực hiện lan truyền xuôi qua các bước thời gian và tính xác suất dự đoán lớp bằng hàm Sigmoid.

**Phân lớp nhị phân với MLP (Bag-of-Embeddings):** Tính trung bình vector nhúng của câu, thực hiện lan truyền xuôi qua tầng ẩn ReLU, tầng đầu ra Sigmoid và tính hàm mất mát Binary Cross-Entropy.

**Phân lớp chuỗi với Vanilla RNN:** Tính toán thủ công trạng thái ẩn qua các bước thời gian với hàm kích hoạt `tanh`, dự đoán nhãn đầu ra và so sánh khả năng nắm bắt trật tự từ giữa RNN và MLP.

**Hồi quy trên trạng thái ẩn của RNN:** Sử dụng trạng thái ẩn cuối để dự đoán giá trị liên tục, tính sai số bình phương trung bình (MSE) và trình bày các tiêu chí đánh giá bài toán hồi quy (MAE, RMSE).

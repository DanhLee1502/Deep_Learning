**CNN + MLP:** Tính tầng ẩn ReLU và xác suất đầu ra sigmoid từ vector đặc trưng TextCNN, so sánh với tầng tuyến tính đơn.

**CNN + RNN:** Tính trạng thái ẩn qua 3 bước thời gian, so sánh với gộp cực đại toàn cục (global max-pooling).

**CNN + LSTM:** Tính đầy đủ cổng quên, cổng vào, cổng ra, ô nhớ $c_t$ và trạng thái ẩn $h_t$ qua 2 bước thời gian.

**CNN + Hồi quy tuyến tính:** Dự đoán điểm số liên tục và tính sai số bình phương.

**CNN đa kênh (Multi-channel CNN):** Tính tích chập trên hai kênh embedding, cộng hệ số điều chỉnh và áp dụng ReLU.

**Câu hỏi thiết kế kiến trúc:** Phân tích ưu điểm, hạn chế khi ghép CNN với MLP, RNN, LSTM.

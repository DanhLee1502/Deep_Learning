**Học đa nhiệm hai đầu ra (Multi-task Learning):** Thiết kế kiến trúc song song kết hợp hồi quy tuyến tính và hồi quy logistic để dự báo nhu cầu cửa hàng trực tuyến, phân tích kích thước tensor và giới hạn của mô hình tuyến tính.

**Phát hiện bất thường hai giai đoạn (Anomaly Detection):** Xây dựng luồng xử lý nối tiếp từ dự báo cảm biến đến phân loại bất thường dựa trên sai số dự báo $r_t$, kèm nguyên tắc chia tập tránh rò rỉ dữ liệu chuỗi thời gian.

**Mạng MLP hồi quy với hàm kích hoạt ReLU:** Thực hiện lan truyền xuôi dự báo tiêu thụ nhiên liệu và chứng minh sự suy biến về phép biến đổi affine khi loại bỏ tính phi tuyến của ReLU.

**Phân loại chuỗi với Vanilla RNN:** Tính toán thủ công trạng thái ẩn qua các bước thời gian cho bài toán phân loại yêu cầu hỗ trợ, phân tích khả năng lưu giữ ngữ cảnh và hiện tượng suy giảm tín hiệu trên chuỗi dài.

**Mô hình LSTM đa nhiệm (Multi-task LSTM):** Phân biệt vai trò ô nhớ dài hạn ($c_t$) với trạng thái ngắn hạn ($h_t$), cơ chế cổng quên ($f_t$) và tính toán đồng thời mức tải dự báo cùng xác suất cảnh báo thiết bị.

**Kiến trúc Seq2Seq (Encoder–Decoder):** Tính toán vector ngữ cảnh cố định, thực hiện giải mã tự hồi quy tham lam (greedy decoding) để dịch lệnh ngắn và phân tích hạn chế nút thắt cổ chai thông tin.

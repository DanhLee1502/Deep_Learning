**Nhận diện và phân loại bài toán chuỗi:** Phân tích đặc trưng của dữ liệu dạng chuỗi (chuỗi thời gian, văn bản) và phân loại các bài toán thực tế theo kiến trúc RNN tương ứng (many-to-many, many-to-one, sequence-to-sequence).

**Cơ chế lan truyền xuôi và BPTT:** Giải thích ý nghĩa các trạng thái ẩn, lợi ích của việc dùng chung trọng số qua các bước thời gian, chứng minh công thức đạo hàm lan truyền ngược qua thời gian (Backpropagation Through Time) và phân tích hiện tượng triệt tiêu/bùng nổ gradient.

**So sánh RNN và mạng truyền thẳng (MLP):** Đối chiếu cấu trúc kết nối, số lượng tham số, khả năng ghi nhớ ngữ cảnh và tiêu chí lựa chọn mô hình phù hợp với từng loại dữ liệu.

**Tính toán thủ công Forward Pass và cập nhật trọng số:** Thực hiện từng bước lan truyền xuôi, tính hàm mất mát Cross-Entropy, tính gradient qua các bước thời gian và cập nhật ma trận trọng số cùng bias bằng Gradient Descent cho bài toán dự đoán ký tự tiếp theo.

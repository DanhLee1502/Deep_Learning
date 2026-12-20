**Phát hiện bất thường hai giai đoạn (Anomaly Detection):** Nối tiếp hồi quy tuyến tính và hồi quy logistic để cảnh báo lưu lượng nước bất thường, kèm cách chia dữ liệu tránh rò rỉ.

**Phân loại chất lượng sản phẩm bằng MLP:** Thiết kế MLP 2–4–1, tính lan truyền xuôi trên mạng tham chiếu 2–2–1 và ra quyết định theo ngưỡng 0,7.

**Kiến trúc Seq2Seq (Encoder–Decoder):** Tính vector ngữ cảnh cố định, giải mã tham lam 2 bước để chuyển lệnh "mở cửa" thành `OPEN DOOR`, phân tích teacher forcing và scheduled sampling.

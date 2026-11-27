---
paths:
  - "backend/evaluation.py"
  - "backend/tests/**/*.py"
  - "outputs/**/*"
---

# Quy tắc kiểm thử, số liệu và báo cáo

- Số liệu chỉ lấy từ bộ kiểm thử có ground truth, ghi kích thước và nguồn của bộ ảnh.
- Tính exact-match accuracy theo số ảnh/biển có nhãn; CER dùng edit distance / tổng ký tự chuẩn; tránh chia cho 0.
- So sánh OCR gốc và OCR qua preprocess trên cùng ảnh, cùng bộ OCR và thiết lập.
- Phân biệt tỷ lệ phát hiện được biển số, tỷ lệ OCR đúng và tỷ lệ end-to-end đúng.
- File CSV chứa ảnh ID, ground_truth, raw_prediction, processed_prediction, trạng thái detection và metric; không ghi dữ liệu riêng tư không cần thiết.
- Không viết "đạt 95%" nếu chưa có bằng chứng chạy thật. Nếu chưa đủ dữ liệu, ghi "chưa đánh giá".

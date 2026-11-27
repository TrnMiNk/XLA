---
paths:
  - "backend/**/*.py"
  - "frontend/app.py"
---

# Quy tắc code xử lý ảnh

- Tách bạch detector, preprocessing, recognizer, pipeline và giao diện; giữ hàm nhỏ, rõ đầu vào/đầu ra.
- Dùng `numpy.ndarray` nhất quán; mô tả ảnh BGR/RGB/gray ở ranh giới giữa module; không sửa trực tiếp ảnh đầu vào.
- Kiểm tra kiểu/dimension của ảnh trước khi gọi OpenCV; đảm bảo box nằm trong kích thước ảnh trước khi crop.
- Phát hiện thất bại phải được biểu diễn rõ ràng, không dùng box tùy ý hoặc số biển giả để che lỗi.
- Mỗi phép tiền xử lý có thể bật/tắt để so sánh; tránh mặc định tiền xử lý luôn cải thiện OCR.
- Mã phải chạy được trên Windows + PowerShell, hạn chế đường dẫn hardcode và GPU-only.

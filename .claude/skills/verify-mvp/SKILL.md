---
name: verify-mvp
description: Kiểm thử demo nhận diện biển số, ghi số liệu thật, kiểm tra khả năng tái lập và lập checklist trước khi nộp.
---

Đọc `CLAUDE.md`, `.claude/references/EVALUATION.md`, mã nguồn và dữ liệu kiểm thử hiện có.

1. Chạy unit tests; báo chính xác lệnh, pass/fail/skip.
2. Nếu có môi trường phù hợp, chạy kiểm thử pipeline thật cho ảnh có biển rõ và ảnh không có biển; ghi lỗi quan sát được.
3. Xác nhận đường dẫn model/requirements/README, ứng dụng chạy trên Windows và xuất CSV hợp lệ.
4. Kiểm tra đánh giá raw-vs-processed dùng cùng bộ nhãn; không dựng số liệu hoặc điền placeholder như kết quả.
5. Liệt kê các lỗi chặn việc nộp, mức ưu tiên và cách khắc phục ngắn nhất.

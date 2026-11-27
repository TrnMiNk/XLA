---
name: implement-mvp
description: Triển khai MVP nhận diện biển số Việt Nam theo các mốc P0/P1 bằng Python, OpenCV, OCR và Streamlit, kiểm chứng sau mỗi bước.
---

Đọc `CLAUDE.md` và `.claude/plans/MVP.md`, kiểm tra repo hiện tại, rồi triển khai mục ưu tiên chưa hoàn thành theo thứ tự P0 → P1.

1. Kiểm tra môi trường, mã hiện có, dataset và checkpoint thực tế; không giả định chúng tồn tại.
2. Chọn thay đổi ít nhất để tạo pipeline chạy thực; ưu tiên ảnh tĩnh trước.
3. Nếu checkpoint biển số thiếu: tìm lựa chọn hợp pháp có nguồn rõ nếu được phép dùng network; nếu không, triển khai fallback contour/ROI thủ công và gắn nhãn rõ.
4. Bổ sung test nhỏ cho chức năng mới, chạy lệnh xác minh có thể chạy được.
5. Cập nhật checklist trong `.claude/plans/MVP.md` chỉ cho việc đã hoàn thành.
6. Báo cáo file thay đổi, cách chạy, bằng chứng chạy, vấn đề, bước kế tiếp. Không tuyên bố hoàn thành những mục chưa kiểm chứng.

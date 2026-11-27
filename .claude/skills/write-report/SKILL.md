---
name: write-report
description: Soạn nội dung báo cáo bài tập lớn Xử lý ảnh PTIT dựa trên mã nguồn, pipeline và số liệu thực nghiệm đã kiểm chứng.
---

Đọc mã nguồn thực tế, README, tài liệu dự án, CSV kết quả nếu có và `.claude/references/EVALUATION.md`.

Soạn báo cáo tiếng Việt với các phần:
1. Giới thiệu vấn đề, mục tiêu và phạm vi.
2. Cơ sở lý thuyết: ảnh số, grayscale, CLAHE, threshold, phát hiện vùng biển số, OCR.
3. Phân tích thiết kế hệ thống và sơ đồ pipeline.
4. Cài đặt: module, công nghệ, luồng dữ liệu, xử lý lỗi.
5. Thực nghiệm: dữ liệu, môi trường, cách đánh giá, số liệu thật, so sánh preprocess/no-preprocess, ảnh minh họa.
6. Hạn chế, hướng phát triển, kết luận, nguồn tham khảo và giấy phép checkpoint/dataset.

Quy tắc: không ghi tính năng không có trong code; chỗ nào chưa có số liệu thì ghi "chưa đo" và nêu việc cần làm. Không phát minh trích dẫn, tên paper hoặc nguồn dataset.

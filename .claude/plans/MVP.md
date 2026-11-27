# Kế hoạch triển khai MVP trước hạn 19/11/2026

## Ưu tiên P0: pipeline chạy thật

- [x] Khảo sát repo + Python hiện có; tạo requirements tối thiểu và `.gitignore`. (Python 3.13.7, ngoài dải 3.10–3.12 nhưng torch/easyocr cài và chạy được.)
- [x] Chuẩn bị 1–3 ảnh có quyền sử dụng và trường hợp không có biển số. (`samples/`: hcm.jpg biển 51F-178.12, vf6.jpg không biển; nguồn trong SOURCES.md.)
- [x] Chọn checkpoint **chuyên biển số** có nguồn rõ (docs/MODEL.md; YOLOv8, Apache-2.0, đã tải, quét pickle, không dùng COCO). Đã kiểm chứng bằng mắt trên 10 ảnh ô tô nguyên chiếc (README P1.6). Có fallback chọn ROI thủ công để không bế tắc.
- [x] Chạy được phát hiện → crop → OCR với ít nhất 1 ảnh (YOLO tự động, `backend/run_samples.py`); hiển thị lỗi hữu ích nếu thất bại. (Mới chạy được ở chế độ ROI THỦ CÔNG trên hcm.jpg; contour tự động chưa đạt: không bắt được biển trong ảnh chỉ có biển, và báo nhầm vùng trên vf6.jpg.)
- [x] Viết OpenCV preprocess (gray, denoise, CLAHE, Otsu). Chưa chọn variant: trên 1 ảnh, crop gốc đúng, ảnh nhị phân sai; cần đo trên bộ lớn hơn ở P2.

## Ưu tiên P1: demo có thể bảo vệ

- [x] Streamlit: upload ảnh, ảnh gốc có box, crop, ảnh tiền xử lý, chuỗi OCR gốc/đã xử lý.
- [ ] Nút/tuỳ chọn để đối chiếu preprocess; không fake dữ liệu.
- [ ] Unit tests cho crop bounding box, tiền xử lý ảnh, normalize OCR, metric.
- [ ] README hướng dẫn setup và run trên Windows.

## Ưu tiên P2: thực nghiệm và báo cáo

- [~] Bộ ảnh có ground truth: mới 15 ảnh (12 có nhãn chuỗi, 6/11 nhãn OCR cần xác nhận), chưa đủ 20 — `samples/labels.csv`.
- [x] CSV raw vs preprocess, exact match, CER, failure cases: `outputs/p2/`, `docs/EVALUATION_P2.md`.
- [x] Biểu đồ và ảnh minh họa đúng/sai: `outputs/p2/*.png`; bảng và hạn chế trong `docs/EVALUATION_P2.md`.
- [ ] Báo cáo gồm đặt vấn đề, lý thuyết, phương pháp, cài đặt, thực nghiệm, kết luận, tài liệu tham khảo.

## Tiêu chí hoàn thành

1. Có lệnh chạy trên máy Windows và log chạy thực.
2. Demo nhận diện được tối thiểu 1 ảnh biển số thực (nếu dữ liệu và model cho phép); khi không được phải công khai lỗi.
3. OpenCV thực hiện ít nhất 2 bước xử lý có thể quan sát.
4. Không tuyên bố độ chính xác khi chưa đo bằng dữ liệu nhãn thật.
5. Báo cáo phản ánh đúng code và thử nghiệm, không nói có chức năng chưa triển khai.

**Nếu thời gian thiếu:** hoàn thành P0 → giao diện tối thiểu P1 → báo cáo phản ánh đúng P0/P1; cắt các mục nâng cao trước, không bỏ kiểm chứng.

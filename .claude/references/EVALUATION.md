# Hướng dẫn đánh giá nhận dạng biển số

## Bộ dữ liệu

- Mỗi ảnh phải có `image_id`, nguồn/giấy phép, `ground_truth` nếu được phép ghi và định dạng biển (một/hai dòng).
- Cùng một tập ảnh cho hai luồng OCR: crop gốc và crop tiền xử lý.
- Không dùng cùng bộ ảnh để tùy chỉnh nhiều lần rồi trình bày kết quả như một bộ test độc lập mà không ghi rõ.

## Metric

- **Detection success rate:** số biển được phát hiện / số ảnh có biển; không tương đương định vị đúng (điều đó cần nhãn box/IoU).
- **Exact match accuracy:** số chuỗi dự đoán khớp hoàn toàn ground truth sau chuẩn hoá có quy tắc / tổng số biển có ground truth.
- **Character Error Rate (CER):** tổng Levenshtein edit distance / tổng số ký tự ground truth. CER có thể lớn hơn 1 khi nhiều ký tự thừa.
- **Latency:** thời gian chạy trên máy cụ thể, ghi CPU/GPU nếu biết; không suy rộng.
- Nhận xét trường hợp sai: biển mờ/nghiêng/thiếu sáng, OCR nhầm ký tự, detector bỏ sót, hậu xử lý sai.

## Cấu trúc bảng gợi ý

`image_id,ground_truth,detected,raw_prediction,processed_prediction,raw_exact,processed_exact,raw_edit_distance,processed_edit_distance`

Dùng nhãn thật và kết quả thật. Không điền dữ liệu ví dụ dưới dạng kết quả cuối cùng.

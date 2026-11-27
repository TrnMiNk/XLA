# Đánh giá P2 (số liệu thật, bộ ảnh nhỏ)

Chạy lại: `.\.venv\Scripts\python.exe backend/run_eval.py` → `outputs/p2/`. Nhãn: `samples/labels.csv`. Cấu hình YOLO cố định `conf=0.25, imgsz=640`; không chọn kết quả theo ground truth.

## Giới hạn của dữ liệu (đọc trước)
- Chỉ **15 ảnh** (13 có biển hợp lệ, 2 không có), **12 ảnh có nhãn chuỗi biển**. Một ảnh sai/đúng làm đổi ~8–9 điểm phần trăm → chênh lệch giữa các phương pháp **không có ý nghĩa thống kê**.
- Nhãn chuỗi do tôi đọc từ ảnh. **6/11 nhãn dùng cho OCR cần người dùng xác nhận** (`needs_user_confirmation`: `xemau`–`xemau5` và `street_motorbike_far` rất mờ). `xemau*` chưa có nguồn/giấy phép.
- **Không có bounding box ground truth → không tính IoU.** "Phát hiện đúng" là kiểm tra bằng mắt (`box_visual_check`), tính ở mức ảnh, không phải đo vị trí.
- Bộ ảnh không phải mẫu ngẫu nhiên: nhiều ảnh xe VinFast, biển rõ → số liệu có thể lạc quan so với thực tế.

## 1. Phát hiện YOLO (mức ảnh, 15 ảnh)
| Nhóm | n | TP | FP | FN | TN | Precision | Recall |
|---|---|---|---|---|---|---|---|
| **Tất cả** | 15 | 11 | 1 | 2 | 1 | 0,917 | 0,846 (F1 0,880) |
| Xe nguyên chiếc (rõ) | 10 | 10 | 0 | 0 | 0 | 1,00 | 1,00 |
| Xe máy ở xa | 1 | 1 | 0 | 0 | 0 | – | 1,00 |
| Ảnh chỉ có biển (crop) | 1 | 0 | 0 | 1 | 0 | – | 0 |
| Xe máy biển nghiêng | 1 | 0 | 0 | 1 | 0 | – | 0 |
| Biển trưng bày "VF8" | 1 | 0 | 1 | 0 | 0 | 0 | – |
| Không biển | 1 | 0 | 0 | 0 | 1 | – | – |

Precision/recall của "xe nguyên chiếc rõ = 1,00" chỉ trên 10 ảnh, không phải tỉ lệ tổng quát. Detection confidence của 11 TP: 0,70–0,88 (độ tin cậy của detector, không phải độ chính xác).

## 2. EasyOCR trên 11 crop do YOLO phát hiện đúng và có nhãn
Cùng crop, cùng EasyOCR, 4 phiên bản. CER = Levenshtein / độ dài GT (trung bình theo ảnh; `cer_alnum_micro` = tổng lỗi / tổng ký tự). "Giữ dấu": bỏ khoảng trắng, giữ `-` `.`. "Chữ/số": chỉ A–Z, 0–9. Không sửa nội dung OCR.

| Phiên bản | Exact (giữ dấu) | Exact (chữ/số) | CER (giữ dấu) | CER (chữ/số) | CER micro (chữ/số) | OCR conf TB | OCR (s/ảnh) | Tiền xử lý (s) |
|---|---|---|---|---|---|---|---|---|
| Crop gốc | 2/11 | 4/11 | 0,228 | 0,174 | 0,180 | 0,719 | 0,09 | 0 |
| Grayscale | 3/11 | 4/11 | 0,174 | **0,121** | **0,124** | 0,718 | 0,17 | 0,06 |
| CLAHE | **5/11** | **5/11** | 0,195 | 0,149 | 0,157 | 0,718 | 0,18 | 0,06 |
| Otsu | 2/11 | 4/11 | 0,205 | 0,144 | 0,146 | 0,729 | 0,17 | 0,06 |

Thời gian: một lần chạy CPU sau khởi động, tiền xử lý phóng crop lên cao 120 px nên OCR chậm gấp ~2 lần crop gốc.

**End-to-end (phát hiện + OCR, chuỗi/chữ-số đúng toàn bộ, trên 12 ảnh có nhãn; ảnh bị bỏ sót tính là sai):** crop gốc 4/12, Grayscale 4/12, CLAHE 5/12, Otsu 4/12 (33–42%). Chuỗi xe máy xa `street_motorbike_far` sai ở cả 4 phiên bản.

## 3. Nguyên nhân lỗi (từ `outputs/p2/ocr_per_image.csv`)
- Nhầm ký tự giống nhau: `3→B` (`B0F33333` thay vì `30F-333.33`), `6→G` (`G0A-…`), `0/3→Z` (`ZK203105`), `A→1` (`731114953`).
- Thiếu/nhầm dấu: `-` bị đọc thành `.` hoặc mất (`30K.188.75`, `30K188.75` so với `30K-188.75`) → exact "giữ dấu" thấp hơn "chữ/số".
- Biển 2 dòng, nghiêng, nhỏ/mờ: `car_rear_angle_vf8`, `street_motorbike_far` sai ở hầu hết phiên bản.
- Otsu sinh ký tự rác ở mép: `xemau4` → `7334134567` (thêm `73` đầu).
- Gray/CLAHE đôi khi chèn thêm ký tự (`30K.1188.75`, `Z0K203C05`).
- Detection: bỏ sót ảnh chỉ có biển và biển xe máy nghiêng; nhận nhầm biển trưng bày.

## 4. Kết luận (thận trọng)
- Trên 11 crop, **không phương pháp tiền xử lý nào tốt hơn crop gốc một cách rõ ràng**. CLAHE có exact cao nhất (5/11 so với 4/11 chữ/số; 5/11 so với 2/11 giữ dấu), Grayscale có CER thấp nhất; Otsu không tốt hơn gốc về exact. Mọi chênh lệch ≤ 1–3 ảnh nên **chưa kết luận** được; cần bộ ảnh lớn hơn và nhãn đã xác nhận.
- Tiền xử lý làm tăng ~2 lần thời gian OCR cho lợi ích chưa chứng minh.
- OCR confidence TB gần như bằng nhau (0,72) giữa các phiên bản và không phản ánh độ đúng.
- Điểm yếu chính của hệ thống là **OCR** (end-to-end 33–42%), không phải phát hiện trên ảnh xe rõ.

## Dữ liệu còn thiếu
Bbox ground truth (để tính IoU); xác nhận nhãn 6 ảnh; nguồn/giấy phép `xemau*`; bộ ảnh lớn và đa dạng hơn (≥ 20 ảnh theo MVP.md, tốt nhất có ban đêm, nhiều biển nghiêng).

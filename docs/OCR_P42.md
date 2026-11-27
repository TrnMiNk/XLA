# P4.2 — Chẩn đoán lỗi OCR và cải thiện (số liệu thật, 11 crop có nhãn)

Dữ liệu: 11 crop do YOLO phát hiện đúng như P2 (`samples/labels.csv`; 6 nhãn chưa xác nhận). Không dùng nhãn để chọn từng kết quả. Kết quả cũ giữ nguyên: `outputs/p2/` (P2), `outputs/p41/` (P4.1). Mới: `outputs/p42/` (cấu hình hiện hành), `outputs/p42_nofacedeskew/` (tắt tính năng mới, trùng khớp P4.1 từng ô), `outputs/p42/diag/` (ảnh và JSON chẩn đoán), `outputs/p42/grid_single.csv` (lưới thử nghiệm). Tái lập: `python backend/run_eval.py p42`.

## 1. Chẩn đoán (`outputs/p42/diag/`)
Tách `reader.detect` (tìm vùng chữ) và nhận dạng, quan sát `readtext(detail=1, paragraph=False)`:
- **Vùng chữ và thứ tự ghép dòng đúng:** detector CRAFT cho 2 vùng ở biển hai dòng (`xemau2`, `car_rear_vf8`) và 1 vùng ở biển một dòng. Lỗi nằm ở **nhận dạng ký tự**, không phải ghép dòng.
- `xemau4` (crop 33×123): biển nghiêng ~4° và có **tem đỏ trắng dính ở mép trái**; hộp chữ bị kéo sang vùng tem nên ký tự đầu bị đọc thành `8`/`1`; `A-` cũng bị nhầm.
- `xemau2` (crop 70×64): biển hai dòng nghiêng; hộp dòng trên hẹp/nghiêng nên ký tự `A` bị cắt hoặc đọc là `1`/`4`.
- Crop nhỏ (< 100 px cao) khiến nhận dạng kém hơn ở mọi biển (xem P4.1: phóng 160 px).

## 2. Thử nghiệm có kiểm soát (lưới 4 tiền xử lý × 4 cấu hình EasyOCR)
| Tiền xử lý (cấu hình mặc định) | EM chữ/số | CER micro |
|---|---|---|
| Phóng 160 px (P4.1) | 7/11 | 0,101 |
| Phóng 240 px | 6/11 | 0,090 |
| Tách mặt biển + phóng 160 | 7/11 | 0,079 |
| **Tách mặt biển + chỉnh nghiêng + phóng 160** | **8/11** | **0,067** |

Tham số EasyOCR: `decoder=beamsearch (beamWidth=5)` và `contrast_ths/adjust_contrast` cho **cùng EM và CER** với mặc định; `add_margin=0,3` **tệ hơn rõ** (EM 2–4/11). Bỏ phiếu giữa 2–4 ứng viên (nhiều chiều cao phóng, CLAHE) chọn theo quy tắc "khớp cấu trúc → đa số → độ tin cậy": EM vẫn 8/11, CER micro 0,056–0,067 nhưng tốn 2–4 lần thời gian, không đáng, nên **không áp dụng**. Không thử giai đoạn tách riêng "mã địa phương/series" vì ký tự hiện đã nằm trong cùng một đoạn ở biển một dòng và không có bằng chứng lỗi do việc này.

## 3. Thay đổi đã áp dụng
`preprocessing.plate_face` (cắt theo mặt biển bằng nhị phân Otsu + đóng/mở hình thái, bỏ tem nhỏ dính mép; chỉ áp dụng nếu vùng tìm được ≥ 60% crop, vùng này đã bao ký tự nên không cắt chữ) và `preprocessing.deskew` (xoay theo góc `minAreaRect`, chỉ khi 0,7° < |góc| ≤ 15°), gọi trong `recognition.read_plate` trước bước phóng 160 px. `FACE_DESKEW=False` tắt (trở về P4.1).

## 4. Trước/sau (cùng 11 crop, 12 ảnh có nhãn cho end-to-end)
| Phiên bản | EM giữ dấu | EM chữ/số | CER chữ/số micro | End-to-end chữ/số (/12) |
|---|---|---|---|---|
| Crop gốc P2 → P4.1 → **P4.2** | 2 → 6 → **7** | 4 → 7 → **8** | 0,180 → 0,101 → **0,067** | 4 → 7 → **8** |
| Grayscale | 3 → 6 → 7 | 4 → 7 → 8 | 0,124 → 0,090 → 0,067 | 4 → 7 → 8 |
| CLAHE | 5 → 7 → 7 | 5 → 7 → 7 | 0,157 → 0,101 → 0,101 | 5 → 7 → 7 |
| Otsu | 2 → 4 → 5 | 4 → 5 → 5 | 0,146 → 0,101 → 0,101 | 4 → 5 → 5 |

Thời gian OCR mỗi ảnh (một lần chạy CPU): P4.1 ≈ 0,25 s, P4.2 ≈ 0,24 s (tách mặt biển + chỉnh nghiêng không đáng kể).

Từng ảnh, crop gốc, P4.1 → P4.2 (chuỗi chữ/số; không ảnh nào kém đi về số lỗi ký tự):
`xemau4` `8344.34567` → `34A.345.67` (**đúng chữ/số**; hiển thị chuẩn hóa `34A-345.67`); `street_motorbike_far` `29-HEL66LU` → `29-DE466.LN` (vẫn sai); `car_rear_vf8` `30K203.05` (đúng, không đổi); các ảnh còn lại không đổi. `hcm.jpg` (ROI thủ công, ngoài tập 11 crop): chữ/số đúng ở cả 4 phiên bản trước và sau; giữ dấu: P4.1 đúng 3/4 (Otsu sai `51F.178.12`), P4.2 đúng 3/4 (crop gốc `51F.178.12` sai dấu, Otsu đúng).

## 5. Còn sai và giới hạn
- `xemau2`: `73414953` (thật `73A-149.53`; ký tự `A` đọc thành `4`, dấu chấm mất) — **chưa sửa được**. `xemau5`: `BF33333` (thật `30F-333.33`), `street_motorbike_far` vẫn sai. 3/11 crop chưa đúng chữ/số.
- Cải thiện được **chọn sau khi xem các ảnh này** (4 tiền xử lý được thử, tiền xử lý thắng dựa trên chẩn đoán tem/nghiêng, không phải tìm kiếm rộng), nhưng vẫn là số liệu trong mẫu, chưa có tập kiểm độc lập; 6/11 nhãn chưa xác nhận.
- Không tự đổi ký tự mơ hồ (A/4, B/8, 3/B...); khi OCR sai giao diện chỉ cảnh báo định dạng và cho nhập chuỗi sửa thủ công (cột riêng của CSV), chuỗi đó không thay kết quả OCR.

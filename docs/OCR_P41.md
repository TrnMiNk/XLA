# P4.1 — Chẩn đoán và cải thiện OCR (số liệu thật, 11 crop có nhãn)

Dữ liệu: cùng 11 crop do YOLO phát hiện đúng như P2 (`samples/labels.csv`; 6 nhãn chưa xác nhận). Kết quả P2 gốc giữ nguyên ở `outputs/p2/`. Kết quả mới: `outputs/p41/`; `outputs/p41_baseline/` là mã mới chạy với `MIN_H=0` (chỉ khác P2 ở cách ghép dòng, xem dưới).
Tái lập: `python backend/run_eval.py p41` (mặc định MIN_H=160) và `python backend/run_eval.py p41_baseline 0`.

## Chẩn đoán
- `xemau2`, `xemau4`: **thứ tự dòng không phải nguyên nhân.** EasyOCR đọc sai ký tự: `xemau4` (crop cao 33 px) ra `1341.34567`, `34A-` bị đọc thành `1341.`; `xemau2` (70 px) ra hai đoạn `731` + `114953`, ký tự `A` thành `1` và mất dấu chấm. Cấu hình `readtext` (allowlist, `paragraph`, `width_ths`) không đổi kết quả; allowlist không ngăn nhầm giữa các ký tự đều nằm trong bảng.
- Nguyên nhân khả dĩ nhất là **crop quá nhỏ** so với đầu vào mà bộ nhận dạng đọc tốt (xem thử nghiệm bên dưới); chưa có bằng chứng về cơ chế bên trong.
- Có một lỗi ghép dòng tiềm ẩn: cách cũ chia dòng theo `y_trên/(h/3)` và làm tròn. Cách mới (`order_boxes`) nhóm theo tâm Y và dùng chiều cao chữ = độ dài cạnh trái của hộp (hộp EasyOCR là tứ giác nghiêng; dùng chiều cao hộp bao ngoài làm biển nghiêng bị gộp thành một dòng, đã gặp và sửa). Trên 11 crop chỉ đổi kết quả của `street_motorbike_far` (cả hai cách đều sai).

## Các cách đã thử (cùng 11 crop, cùng tiêu chí, chuỗi chữ/số)
| Cách | EM (raw) | CER micro (raw) | EM (CLAHE) | CER micro (CLAHE) |
|---|---|---|---|---|
| Cũ (P2) | 4/11 | 0,180 | 5/11 | 0,157 |
| Phóng crop cao ≥160 px trước OCR | **7/11** | **0,101** | 7/11 | 0,101 |
| Đọc từng dòng riêng (tách theo hình chiếu mực + `recognize`) | 0/11 | 0,40 | 0/11 | 0,35 |
| Phóng + tách dòng + `readtext` từng dòng | 6/11 | 0,225 | 6/11 | 0,146 |

Đọc riêng từng dòng bị loại: tệ hơn nhiều (đọc cả viền biển thành ký tự). Độ nhạy của chiều cao phóng (raw / CLAHE, EM): 64 px: 3/5; 96 px: 3/5; 128 px: 6/6; 160 px: 7/7; 240 px: 6/8; 320 px: 6/6. Từ 128 px trở lên ổn định cải thiện; chọn 160 (giữa vùng ổn định, không phải giá trị tốt nhất). **Lưu ý: ngưỡng này được chọn trên chính 11 ảnh dùng để đánh giá, nên số liệu là trong mẫu, chưa có tập kiểm độc lập.**

## Trước/sau (P2 gốc → P4.1, 11 crop)
| Phiên bản | EM giữ dấu | EM chữ/số | CER chữ/số (micro) | End-to-end chữ/số (/12) | OCR s/ảnh |
|---|---|---|---|---|---|
| Crop gốc | 2 → 6 | 4 → 7 | 0,180 → 0,101 | 4 → 7 | 0,08 → 0,25 |
| Grayscale | 3 → 6 | 4 → 7 | 0,124 → 0,090 | 4 → 7 | 0,17 → 0,24 |
| CLAHE | 5 → 7 | 5 → 7 | 0,157 → 0,101 | 5 → 7 | 0,16 → 0,24 |
| Otsu | 2 → 4 | 4 → 5 | 0,146 → 0,101 | 4 → 5 | 0,16 → 0,24 |

Không phiên bản nào kém đi về tổng thể. Ở mức từng ảnh có suy giảm cục bộ: `xemau5` crop gốc `B0F33333` → `BF33333` (thêm 1 lỗi). **Hai ảnh người dùng nêu vẫn sai:** `xemau4` → `8344.34567` (GT `34A-345.67`), `xemau2` → `7314953` (GT `73A-149.53`); `car_rear_angle_vf8` (`ZK203105`) và `xemau`, `xemau3`, `car_street_front_far` được sửa. Chi phí: OCR chậm hơn khoảng 3 lần trên crop gốc (một lần chạy CPU).

## Kiểm tra định dạng (`recognition.check_format`)
Cấu trúc biển dân dụng phổ biến: 2 số tỉnh + series (1 chữ, hoặc chữ + chữ/số) + 4–5 số; chữ cái trong bảng `ABCDEFGHKLMNPRSTUVXYZ`. Chuỗi hiển thị chuẩn hóa chỉ thêm `-` và `.`, **không đổi ký tự** (không sửa A/4, B/8, G/6, I/1). Không khớp (biển quân đội, ngoại giao, hay OCR sai) chỉ gây cảnh báo, chuỗi không bị sửa. Đây là kiểm tra cấu trúc, không xác minh đúng/sai: `xemau2` có OCR confidence 0,998 nhưng sai.

## Kết luận và giới hạn
Phóng crop nhỏ trước OCR là cải thiện nhất quán trên tập này nhưng không sửa được hai ca người dùng nêu, và chưa kiểm trên tập độc lập. Ngoài ra: nhãn 6/11 ảnh chưa xác nhận; cải thiện chủ yếu giảm lỗi ở crop cao dưới 160 px.

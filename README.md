# Nhận diện biển số xe Việt Nam (PTIT – Xử lý ảnh)

MVP: ảnh tĩnh → vùng biển số (YOLOv8 / contour / ROI thủ công) → crop → tiền xử lý OpenCV → EasyOCR. Backend (P0) + giao diện Streamlit (P1).

## Cài đặt (Windows, PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
Thư viện: numpy, opencv-python, easyocr (kéo theo torch), streamlit, pandas, pytest. Lần chạy EasyOCR đầu tiên tải model, cần mạng.
Đã thử với Python 3.13.7 (CLAUDE.md đề xuất 3.10–3.12).

## Checkpoint YOLO
Tải trọng số theo `docs/MODEL.md` vào `models/plate_yolov8_best.pt` (không commit). Thiếu file thì giao diện ẩn chế độ YOLO.

## Chạy
```powershell
.\.venv\Scripts\python.exe -m pytest backend/tests -q
```
Ví dụ dùng pipeline (chế độ thủ công, ROI = toàn ảnh):
```python
import cv2
from backend import pipeline
img = cv2.imread("samples/hcm.jpg")
r = pipeline.run(img, roi=(0, 0, img.shape[1], img.shape[0]))  # ROI thủ công
print(r["mode"], r["ocr"])  # mặc định method="yolo"; method="contour" để dùng contour  # {raw, gray, enhanced, binary: (chuỗi, conf)}
```
Chạy từ thư mục gốc dự án. Giao diện: `..venvScriptspython.exe -m streamlit run frontend/app.py`.

## Kết quả kiểm chứng phát hiện (P1.6) — thật, thủ công, chưa phải độ chính xác
Chạy lại: `.\.venv\Scripts\python.exe backend/run_samples.py yolo` (hoặc `contour`) → `outputs/p16/` (ảnh có box, crop, `results_*.csv` gồm detection conf, OCR conf, thời gian). Lưới tham số: `outputs/p16/detect_grid.csv`.

**15 ảnh trong `samples/`, YOLO mặc định (`conf=0.25`, `imgsz=640`), đối chiếu bằng mắt:**
- Đúng, box nằm trên biển: **11** (10 ảnh ô tô nguyên chiếc: `car_*`, `xemau`–`xemau5`; 1 xe máy ở xa `street_motorbike_far`). Detection conf 0,70–0,88.
- Bỏ sót: **2** — `hcm.jpg` (ảnh chỉ có biển, ngoài phân phối huấn luyện) và `motorbike_tilted.jpg` (xe máy, biển nghiêng nhiều, ở mọi `conf`/`imgsz` đã thử).
- False positive: **1** — `car_showroom_vf8.jpg` (biển trưng bày ghi "VF8", conf 0,72; OCR đọc đúng chữ "VF8", nhưng đó không phải biển số).
- Không biển, không báo nhầm: **1** — `vf6.jpg`.
- Thời gian một ảnh sau khi nạp model (CPU, lần chạy đơn): YOLO ~0,03–0,09 s; cả pipeline (YOLO + 4 lần OCR) ~0,5–1 s (ảnh đầu tiên có thể ~3 s).
- Contour (dự phòng) trên cùng bộ ảnh: luôn báo một vùng (kể cả `vf6`, `motorbike_tilted`), 4/11 ảnh ô tô có chuỗi OCR không rỗng (một là biển trưng bày "VF8"), còn lại rỗng — không dùng làm phương án chính.

**Tham số thử (`detect_grid.csv`):** `conf` 0,10/0,25 × `imgsz` 640/960/1280. Trên 10 ảnh xe, `conf=0,10` không thêm phát hiện đúng nào; `imgsz=1280` thêm box thừa (vd. `car_front_vf8`: box thứ hai conf 0,50 ở mép trên ảnh) và vài box sai trên `hcm`; `imgsz=640/960` giống nhau trên ảnh xe. Giữ `conf=0,25, imgsz=640`. Không hạ ngưỡng để có thêm phát hiện.
**Padding 0/5/10% quanh box:** không cải thiện nhất quán (5% giúp vài ảnh, làm sai `car_rear_angle_vf8`), box xe nguyên chiếc không bị cắt thiếu → không thêm padding.
**Kiểm tra backend:** ảnh đọc bằng `cv2.imread` (BGR) và đưa thẳng cho Ultralytics (nhận BGR từ numpy); tọa độ box trả về theo ảnh gốc (đã xác nhận khớp biển khi vẽ lên), `clamp_box` giới hạn trong ảnh.

**OCR (bước yếu hơn):** đối chiếu bằng mắt trên 5 ảnh `xemau*` (ground truth tôi đọc: `60A-696.96`, `73A-149.53`, `37A-999.99`, `34A-345.67`, `30F-333.33`), OCR crop gốc cho `G0A-696.96`, `731114953`, `374999.99`, `1341.34567`, `B0F33333` → **0/5 đúng toàn chuỗi** (sai 1–4 ký tự, chủ yếu ký tự dễ nhầm 0/B/A/3 và dấu). Với `car_rear_vf8` EasyOCR đọc đúng `30K203.05` (conf 0,98). Đây là quan sát nhỏ, không phải số liệu đánh giá; đo chính thức ở P2.
Detection confidence (YOLO) ≠ OCR confidence (EasyOCR) ≠ độ chính xác trên nhãn thật (chưa đo).

## Đánh giá P2
Xem `docs/EVALUATION_P2.md` (bảng số liệu, nguyên nhân lỗi, giới hạn). Kết quả: `outputs/p2/` (CSV + `ocr_variants.png`, `cer_per_image.png`, `examples.png`). Chạy lại: `.\.venv\Scripts\python.exe backend/run_eval.py`. Tóm tắt: YOLO P=0,92/R=0,85 trên 15 ảnh (mức ảnh, mắt kiểm tra, không IoU); OCR end-to-end 4–5/12; chưa có phương pháp tiền xử lý nào hơn crop gốc rõ ràng.

## Cải thiện OCR (P4.1)
Xem `docs/OCR_P41.md`: phóng crop trước OCR (EM chữ/số 4/11 → 7/11 trên crop gốc, trong mẫu), ghép dòng theo tâm Y, kiểm tra định dạng biển (không sửa ký tự). Kết quả P2 gốc giữ ở `outputs/p2/`, kết quả mới ở `outputs/p41/`.

## Cải thiện OCR (P4.2)
Xem `docs/OCR_P42.md`: tách mặt biển (bỏ tem/viền) + chỉnh nghiêng trước OCR; EM chữ/số 4/11 (P2) → 7/11 (P4.1) → 8/11 (P4.2) trên crop gốc, trong mẫu, chưa có tập kiểm độc lập; `xemau2` vẫn sai.

## Giới hạn hiện tại
- YOLO fine-tune trên dataset không phải Việt Nam; thử 15 ảnh: bỏ sót ảnh chỉ có biển và xe máy biển nghiêng, 1 false positive (biển trưng bày). Chưa đánh giá có nhãn bounding box.
- OCR thường sai 1–4 ký tự trên biển Việt Nam (0/5 đúng toàn chuỗi trên `xemau*`).
- Contour chỉ là phương án dự phòng, thường báo nhầm.
- ROI thủ công gắn nhãn `manual`, không phải tự động.
- Chưa đo độ chính xác trên bộ ảnh có nhãn.

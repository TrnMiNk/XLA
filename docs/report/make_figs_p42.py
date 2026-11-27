"""Hình cho mục P4.2 của báo cáo, tạo từ dữ liệu và hàm thật. Chạy từ docs/report bằng .venv của dự án: python make_figs_p42.py"""
import sys
from pathlib import Path

import cv2
import matplotlib
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

R = Path(__file__).resolve().parents[2]
H = Path(__file__).resolve().parent / "Hinhve"
sys.path.insert(0, str(R))
from backend import detection, preprocessing, recognition  # noqa: E402

# --- Hình 1: các bước thật của P4.2 trên 4 crop (đúng, đúng chữ/số, nhầm A->4, thất bại) ---
ROWS = [("car_rear_vf8.jpg", "30K203.05", "đúng"), ("xemau4.jpg", "34A34567", "đúng chữ/số"),
        ("xemau2.jpg", "73A14953", "còn sai (A thành 4)"), ("xemau5.jpg", "30F33333", "còn sai")]
STAGES = ["Crop gốc (YOLO)", "Mặt biển (cắt bớt viền)", "Sau chỉnh nghiêng", "Sau phóng (cao 160 px)"]
fig, ax = plt.subplots(len(ROWS), 4, figsize=(6.4, 1.3 * len(ROWS) + 0.3))
for i, (name, gt, note) in enumerate(ROWS):
    img = cv2.imread(str(R / "samples" / name))
    box = detection.detect_yolo(img)[0]
    crop = detection.crop(img, detection.clamp_box(box, img.shape))
    face, ang = preprocessing.plate_face(crop)
    desk = preprocessing.deskew(face, ang)
    s = recognition.MIN_H / desk.shape[0]
    big = cv2.resize(desk, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC) if desk.shape[0] < recognition.MIN_H else desk
    text, conf = recognition.read_plate(crop)
    for j, im in enumerate([crop, face, desk, big]):
        ax[i, j].imshow(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        ax[i, j].set_xticks([]); ax[i, j].set_yticks([])
        if i == 0:
            ax[i, j].set_title(STAGES[j], fontsize=8)
    ax[i, 0].set_ylabel(name.replace(".jpg", "") + f"\n(góc {ang:.1f}°)", fontsize=7)
    ax[i, 3].set_xlabel(f"OCR: [{text}]\nnhãn [{gt}]: {note}", fontsize=7, labelpad=2)
fig.tight_layout()
fig.savefig(H / "p42_pipeline.png", dpi=200)
plt.close(fig)

# --- Hình 2: chẩn đoán trên crop CHƯA cắt mặt biển (outputs/p42/diag), hộp xanh = vùng chữ của EasyOCR ---
DIAG = [("xemau4_h160.png", "xemau4: hộp chữ bắt đầu trước chữ 3, gần tem; kết quả 8344.34567"),
        ("xemau2_h160.png", "xemau2: hộp dòng trên không bao hết chữ A; kết quả 73 + 14953"),
        ("car_rear_vf8_h160.png", "car_rear_vf8: hai hộp đúng hai dòng; kết quả 30K + 203.05")]
fig, ax = plt.subplots(len(DIAG), 1, figsize=(6.4, 1.45 * len(DIAG)))
for a, (f, t) in zip(ax, DIAG):
    a.imshow(cv2.cvtColor(cv2.imread(str(R / "outputs" / "p42" / "diag" / f)), cv2.COLOR_BGR2RGB))
    a.set_title(t, fontsize=7.5); a.axis("off")
fig.tight_layout()
fig.savefig(H / "p42_diag.png", dpi=200)
plt.close(fig)

# --- Hình 3: so sánh P2 / P4.1 / P4.2 từ các CSV đã lưu ---
VN = {"raw": "Crop gốc", "gray": "Grayscale", "enhanced": "CLAHE", "binary": "Otsu"}
dfs = {n: pd.read_csv(R / "outputs" / d / "ocr_summary.csv").set_index("variant") for n, d in (("P2", "p2"), ("P4.1", "p41"), ("P4.2", "p42"))}
order = list(VN)
fig, ax = plt.subplots(1, 2, figsize=(6.4, 2.5))
w = 0.26
for k, (n, d) in enumerate(dfs.items()):
    ax[0].bar([i + (k - 1) * w for i in range(4)], d.loc[order, "exact_alnum"], w, label=n)
    ax[1].bar([i + (k - 1) * w for i in range(4)], d.loc[order, "cer_alnum_micro"], w, label=n)
ax[0].set_title("Số crop khớp toàn chuỗi (chữ/số)", fontsize=8.5); ax[1].set_title("CER micro (chữ/số), thấp hơn là tốt hơn", fontsize=8.5)
for a in ax:
    a.set_xticks(range(4)); a.set_xticklabels([VN[v] for v in order], fontsize=8); a.tick_params(labelsize=8); a.legend(fontsize=8)
fig.tight_layout()
fig.savefig(H / "p42_compare.png", dpi=200)
plt.close(fig)
print("ok")

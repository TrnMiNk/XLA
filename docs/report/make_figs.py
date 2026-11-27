"""Tạo hình cho báo cáo từ dữ liệu thật (outputs/p2, outputs/p16, samples). Chạy từ docs/report: python make_figs.py (dùng .venv của dự án)"""
import shutil
from pathlib import Path

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

R = Path(__file__).resolve().parents[2]
H = Path(__file__).resolve().parent / "Hinhve"

for n in ("ocr_variants.png", "cer_per_image.png", "examples.png"):
    shutil.copy(R / "outputs" / "p2" / n, H / n)

# Sơ đồ luồng xử lý
steps = ["Ảnh tải lên\n(JPG/PNG)", "YOLOv8\nphát hiện biển", "Cắt vùng\nbiển số", "OpenCV\ntiền xử lý", "EasyOCR\nnhận dạng", "Kết quả\n(chuỗi, độ tin cậy)"]
fig, ax = plt.subplots(figsize=(11, 1.9)); ax.axis("off"); ax.set_xlim(0, 11); ax.set_ylim(0, 1.6)
for i, s in enumerate(steps):
    x = 0.1 + i * 1.82
    ax.add_patch(FancyBboxPatch((x, 0.3), 1.5, 1.0, boxstyle="round,pad=0.03", fc="#e8f0fe", ec="#1a3d7c"))
    ax.text(x + 0.75, 0.8, s, ha="center", va="center", fontsize=9)
    if i < len(steps) - 1:
        ax.annotate("", xy=(x + 1.8, 0.8), xytext=(x + 1.53, 0.8), arrowprops=dict(arrowstyle="->", color="#1a3d7c"))
fig.savefig(H / "pipeline.png", dpi=200, bbox_inches="tight"); plt.close(fig)

# Ví dụ phát hiện thật: đúng (box từ outputs/p16), bỏ sót, nhận nhầm
cells = [("car_rear_vf8_yolo_box.jpg", "xe ô tô (nhìn sau), phát hiện đúng (conf 0,86)"),
         ("car_front_vf8_yolo_box.jpg", "xe ô tô (nhìn trước), phát hiện đúng (conf 0,85)"),
         ("car_showroom_vf8_yolo_box.jpg", "biển trưng bày \"VF8\": nhận nhầm (conf 0,72)"),
         ("motorbike_tilted_yolo_box.jpg", "xe máy biển nghiêng: bỏ sót (không có box)")]
fig, ax = plt.subplots(2, 2, figsize=(9, 6.2))
for a, (f, t) in zip(ax.ravel(), cells):
    p = R / "outputs" / "p16" / f
    img = cv2.imread(str(p)) if p.exists() else cv2.imread(str(R / "samples" / f.replace("_yolo_box", "")))
    a.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)); a.set_title(t, fontsize=8); a.axis("off")
fig.tight_layout(); fig.savefig(H / "detect_examples.png", dpi=130); plt.close(fig)

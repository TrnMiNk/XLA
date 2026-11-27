"""Sinh bảng phụ lục từ samples/labels.csv và outputs/p2/ocr_per_image.csv -> Chuong/bang_phu_luc.tex. Chạy từ docs/report."""
from pathlib import Path

import pandas as pd

R = Path(__file__).resolve().parents[2]
BS = chr(92)  # dấu gạch chéo ngược


def esc(s):
    s = str(s)
    for a, b in (("_", BS + "_"), ("&", BS + "&"), ("%", BS + "%"), ("#", BS + "#")):
        s = s.replace(a, b)
    return s


def tt(s):
    return BS + "texttt{" + esc(s).replace(BS + "_", BS + "_" + BS + "allowbreak ") + "}"


ROW_END = " " + BS + BS + " " + BS + "hline"
SRC = {
    "car_front_vf8.jpg": "Commons: Newone - deep ocean VinFast VF 8 005.jpg (CC BY-SA 4.0)",
    "car_rear_vf8.jpg": "Commons: Newone - deep ocean VinFast VF 8 001.jpg (CC BY-SA 4.0)",
    "car_rear_angle_vf8.jpg": "Commons: Newone - deep ocean VinFast VF 8 007.jpg (CC BY-SA 4.0)",
    "car_street_front.jpg": "Commons: Newone - deep ocean electric SUV VinFast VF 8 002.jpg (CC BY-SA 4.0)",
    "car_street_front_far.jpg": "Commons: Newone - deep ocean electric SUV VinFast VF 8 001.jpg (CC BY-SA 4.0)",
    "street_motorbike_far.jpg": "Commons: Newone - VinFast VF 8 all new concept 09.jpg (CC BY-SA 4.0)",
    "hcm.jpg": "Commons: Vietnamese plate for Ho Chi Minh City.jpg (CC BY-SA 4.0)",
    "motorbike_tilted.jpg": "Commons: Xe đổ chế lâm tặc ... Easô- 2013-11-04 10-52.jpg (CC BY-SA 3.0)",
    "car_showroom_vf8.jpg": "Commons: In front of the hood of VinFast VF8.jpg (CC BY-SA 4.0)",
    "vf6.jpg": "Commons: NewOne - red electric Suv VinFast VF 6.jpg (CC BY-SA 4.0)",
}
CAT = {"whole_vehicle": "xe nguyên chiếc", "whole_vehicle_far_motorbike": "xe máy ở xa", "plate_only": "chỉ có biển",
       "tilted_motorbike": "xe máy nghiêng", "display_plate": "biển trưng bày", "no_plate": "không có biển"}
STATUS = {"read_from_image_by_assistant": "đọc từ ảnh", "needs_user_confirmation": "chưa xác nhận", "unreadable": "không đọc được"}

lab = pd.read_csv(R / "samples" / "labels.csv", keep_default_na=False)
out = [
    BS + "begin{table}[htbp]", BS + "centering",
    BS + "caption{Danh sách ảnh thử nghiệm, nhãn và nguồn.}", BS + "label{tab:pl_images}", BS + "footnotesize",
    BS + "begin{tabular}{|p{3.0cm}|p{2.0cm}|p{1.9cm}|p{1.7cm}|p{4.2cm}|}", BS + "hline",
    " & ".join(BS + "textbf{" + h + "}" for h in ("Ảnh", "Loại", "Nhãn chuỗi", "Trạng thái nhãn", "Nguồn")) + " " + BS + BS + " " + BS + "hline",
]
for r in lab.itertuples():
    cells = [tt(r.image), CAT.get(r.category, esc(r.category)), esc(r.gt_plate) or "--",
             STATUS.get(r.label_status, esc(r.label_status)), esc(SRC.get(r.image, "chưa ghi nguồn và giấy phép"))]
    out.append(" & ".join(cells) + ROW_END)
out += [BS + "end{tabular}", BS + "end{table}", ""]

o = pd.read_csv(R / "outputs" / "p2" / "ocr_per_image.csv", keep_default_na=False)
t = o.pivot(index="image", columns="variant", values="ocr")
gt = o.drop_duplicates("image").set_index("image")["gt"]
out += [
    BS + "begin{table}[htbp]", BS + "centering",
    BS + "caption{Chuỗi OCR theo từng ảnh và phiên bản (nguyên văn đầu ra của hệ thống).}", BS + "label{tab:pl_ocr}", BS + "scriptsize", BS + "setlength{" + BS + "tabcolsep}{3pt}",
    BS + "begin{tabular}{|l|l|l|l|l|l|}", BS + "hline",
    " & ".join(BS + "textbf{" + h + "}" for h in ("Ảnh", "Nhãn", "Crop gốc", "Grayscale", "CLAHE", "Otsu")) + " " + BS + BS + " " + BS + "hline",
]
for img in gt.index:
    cells = [tt(img[:-4]), esc(gt[img])] + [esc(t.loc[img, v]) or "(rỗng)" for v in ("raw", "gray", "enhanced", "binary")]
    out.append(" & ".join(cells) + ROW_END)
out += [BS + "end{tabular}", BS + "end{table}"]
(Path(__file__).resolve().parent / "Chuong" / "bang_phu_luc.tex").write_text("\n".join(out), encoding="utf-8")

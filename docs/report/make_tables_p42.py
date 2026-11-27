"""Sinh bảng P4.2 cho báo cáo từ các CSV đã lưu (không nhập tay số liệu). Chạy từ docs/report: python make_tables_p42.py"""
from pathlib import Path

import pandas as pd

R = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "Chuong"
BS = chr(92)
ROW = " " + BS + BS + " " + BS + "hline"
VN = {"raw": "Crop gốc", "gray": "Grayscale", "enhanced": "CLAHE", "binary": "Otsu"}
S = {n: pd.read_csv(R / "outputs" / d / "ocr_summary.csv").set_index("variant") for n, d in (("P2", "p2"), ("P4.1", "p41"), ("P4.2", "p42"))}


def f(x, nd):
    return f"{x:.{nd}f}".replace(".", ",")


def cell(col, nd=None, scale=None):
    parts = []
    for n in ("P2", "P4.1", "P4.2"):
        v = S[n].loc[k, col]
        parts.append(str(int(v)) if nd is None else f(v, nd))
    return " / ".join(parts)


def table(caption, label, heads, cols):
    out = [BS + "begin{table}[htbp]", BS + "centering", BS + "caption{" + caption + "}", BS + "label{" + label + "}", BS + "small",
           BS + "setlength{" + BS + "tabcolsep}{4pt}", BS + "begin{tabular}{|l|" + "c|" * len(heads) + "}", BS + "hline",
           " & ".join(BS + "textbf{" + h + "}" for h in ["Phiên bản"] + heads) + " " + BS + BS + " " + BS + "hline"]
    global k
    for k in VN:
        out.append(" & ".join([VN[k]] + [c() for c in cols]) + ROW)
    out += [BS + "end{tabular}", BS + "end{table}", ""]
    return out


# Bảng A: số crop (trên 11) và end-to-end (trên 12 ảnh có nhãn, ảnh bị bỏ sót tính là sai)
a = table("Số crop khớp toàn chuỗi (trên 11) và số ảnh đúng đầu cuối (trên 12, bỏ sót tính là sai); mỗi ô là P2 / P4.1 / P4.2.",
          "tab:p42_count", ["EM giữ dấu", "EM chữ/số", "Đầu cuối chữ/số"],
          [lambda: cell("exact_orig"), lambda: cell("exact_alnum"), lambda: cell("exact_alnum")])
# Bảng B: CER macro, micro và thời gian
b = table("CER macro, CER micro (chữ/số) và thời gian OCR mỗi ảnh (giây, một lần chạy CPU); mỗi ô là P2 / P4.1 / P4.2.",
          "tab:p42_cer", ["CER macro", "CER micro", "Thời gian OCR (s)"],
          [lambda: cell("cer_alnum", 3), lambda: cell("cer_alnum_micro", 3), lambda: cell("sec_ocr", 3)])
(OUT / "bang_p42.tex").write_text("\n".join(a + b), encoding="utf-8")

# Phụ lục: chuỗi OCR của P4.2 theo ảnh và phiên bản
o = pd.read_csv(R / "outputs" / "p42" / "ocr_per_image.csv", keep_default_na=False)
t = o.pivot(index="image", columns="variant", values="ocr")
gt = o.drop_duplicates("image").set_index("image")["gt"]


def esc(s):
    for x, y in (("_", BS + "_"), ("&", BS + "&"), ("%", BS + "%"), ("#", BS + "#")):
        s = s.replace(x, y)
    return s


rows = [BS + "begin{table}[htbp]", BS + "centering",
        BS + "caption{Chuỗi OCR của phiên bản P4.2 theo từng ảnh và phiên bản đầu vào (nguyên văn đầu ra của hệ thống).}", BS + "label{tab:pl_ocr42}",
        BS + "scriptsize", BS + "setlength{" + BS + "tabcolsep}{3pt}", BS + "begin{tabular}{|l|l|l|l|l|l|}", BS + "hline",
        " & ".join(BS + "textbf{" + h + "}" for h in ("Ảnh", "Nhãn", "Crop gốc", "Grayscale", "CLAHE", "Otsu")) + ROW]
for img in gt.index:
    rows.append(" & ".join([BS + "texttt{" + esc(img[:-4]).replace(BS + "_", BS + "_" + BS + "allowbreak ") + "}", esc(gt[img])]
                           + [esc(t.loc[img, v]) or "(rỗng)" for v in ("raw", "gray", "enhanced", "binary")]) + ROW)
rows += [BS + "end{tabular}", BS + "end{table}"]
(OUT / "bang_phu_luc_p42.tex").write_text("\n".join(rows), encoding="utf-8")
print("ok")

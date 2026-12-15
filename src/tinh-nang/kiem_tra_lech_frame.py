"""Rà độ lệch một frame bằng evalkit. Chỉ đọc dữ liệu và in báo cáo Markdown."""

import sys
from itertools import groupby
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit import SEQS, load_seq
from evalkit.core import match_boxes


def compare(seq):
    """Mỗi frame đủ điều kiện có một dòng gồm GT, TP sớm, TP đúng và TP muộn."""
    labels, preds = seq["labels"], seq["preds"]
    gaps = set(seq["gaps"])
    table = {}
    for f in range(1, seq["n_frames"] - 1):
        # Gap g nằm giữa g−1 và g. Cả hai phía phải thuộc cùng đoạn liên tục.
        if f in gaps or f + 1 in gaps:
            continue
        boxes = labels["box"][labels["frame"] == f]
        hits = []
        for offset in (-1, 0, 1):
            candidates = preds["box"][preds["frame"] == f + offset]
            hits.append(len(match_boxes(boxes, candidates, 0.3)))
        table[f] = np.array([len(boxes), *hits])
    return table


def flags(a, b):
    """Lấy các đoạn liên tiếp mà cả hai phiên bản cùng cải thiện khi dịch."""
    if a.keys() != b.keys() or any(a[f][0] != b[f][0] for f in a):
        raise ValueError("Cần cùng frame và số nhãn cho hai phiên bản.")
    for direction, column in [(-1, 1), (1, 3)]:
        candidates = []
        for f in sorted(a):
            gain = min(row[column] - row[2] for row in (a[f], b[f]))
            if gain >= 2 and 10 * gain >= 3 * a[f][0]:
                candidates.append(f)
        # Trong mỗi dãy liên tiếp, hiệu giữa frame và chỉ số luôn bằng nhau.
        for _, run in groupby(enumerate(candidates), key=lambda pair: pair[1] - pair[0]):
            frames = [f for _, f in run]
            if len(frames) >= 3:
                yield direction, frames


def main():
    print("# Kiểm tra đồng bộ theo thời gian · Cả hai phiên bản")
    print(
        "\nGiữ nhãn ở f, so dự đoán tại f−1, f và f+1 bằng IoU BEV ≥ 0,3 trong tọa độ lưu sẵn. "
        "Loại các frame biên và cặp qua gap. Cảnh báo khi cùng một chiều dịch tăng ít nhất 2 TP "
        "và 30 điểm phần trăm recall ở cả hai bản trong ít nhất 3 frame liền nhau. "
        "Đây là ngưỡng sàng lọc, chưa phải kết luận lỗi."
    )
    print("\n| Seq | Vùng | Bản | GT | TP f−1 | TP đúng f | TP f+1 |")
    print("|---|---|---|---:|---:|---:|---:|")
    screened = marked = 0
    for seq in SEQS:
        tables = [compare(load_seq(seq, v1=old)) for old in (True, False)]
        alerts = list(flags(*tables))
        hits = {f for _, frames in alerts for f in frames}
        screened += len(tables[0])
        marked += len(hits)
        segments = [
            (f"{frames[0]}–{frames[-1]} (thử {direction:+d})", frames)
            for direction, frames in alerts
        ]
        rest = [f for f in tables[0] if f not in hits]
        segments.append(("Ngoài cảnh báo" if hits else "Không cảnh báo", rest))
        for title, frames in segments:
            if not frames:
                continue
            for version, table in zip(("v1", "v2"), tables):
                totals = np.sum([table[f] for f in frames], axis=0)
                print(f"| {seq[-2:]} | {title} | {version} | " + " | ".join(map(str, totals)) + " |")
    print(
        f"\nĐã sàng lọc {screened} frame có đủ hai phía. Đưa {marked} frame vào danh sách ưu tiên. "
        "Chưa đánh giá độ chính xác vì thiếu nhãn chuẩn."
    )
    print(
        "\nKiểm lại timestamp, hệ tọa độ và chuyển động trước khi kết luận. "
        "Cảnh tĩnh, vật dày đặc hoặc xe đang di chuyển có thể làm thay đổi tỷ lệ khớp. "
        "Không sử dụng phép dịch để tính điểm chính thức."
    )


if __name__ == "__main__":
    main()

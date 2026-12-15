# Tái lập số liệu — Nhóm P3riod (Mã nhóm: P3RIOD)

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --iou 0.7
python -m evalkit --metrics all --iou 0.7
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số (hoặc cách đếm) | Giải thích chênh lệch |
| --- | --- | ---: | ---: | ---: | --- | --- |
| Recall | v1 | 83,4% (0,8338) | 83,4% (83,38%) | 0,0 đpt | `5683 / 6816` (TP / số hộp nhãn) | Khớp chính xác tuyệt đối với `model_report.json` |
| Recall | v2 | 79,8% (0,7978) | 79,8% (79,78%) | 0,0 đpt | `5438 / 6816` (TP / số hộp nhãn) | Khớp chính xác tuyệt đối; giảm **−3,59 đpt** (−3,6 đpt làm tròn, −245 TP) so với v1 |
| Precision | v1 | 96,8% (0,9683) | 96,8% (96,83%) | 0,0 đpt | `5683 / 5869` (TP / số hộp dự đoán) | Khớp chính xác tuyệt đối |
| Precision | v2 | 95,9% (0,9586) | 95,9% (95,86%) | 0,0 đpt | `5438 / 5673` (TP / số hộp dự đoán) | Khớp chính xác tuyệt đối; giảm **−0,97 đpt** (làm tròn −1,0 đpt theo 4 chữ số thập phân, hoặc −0,9 đpt nếu trừ hai số đã làm tròn 1 chữ số) |
| IDSW | v1 | 49 | 49 | 0 | `49` lần (đếm mọi lần pred ID đổi giữa lần khớp hiện tại và lần khớp gần nhất trước đó trên cùng track nhãn, không bắt buộc frame liền kề) | Khớp chính xác tuyệt đối |
| IDSW | v2 | 94 | 94 | 0 | `94` lần (cùng định nghĩa trên) | Khớp chính xác tuyệt đối; tăng **+45 lần** (+91,8%, gần gấp đôi v1) |
| Frag | v1 | 207 | 207 | 0 | `207` lần (tổng `max(0, số đoạn khớp liên tiếp − 1)` trên tất cả track nhãn) | Khớp chính xác tuyệt đối |
| Frag | v2 | 225 | 225 | 0 | `225` lần (cùng định nghĩa trên) | Khớp chính xác tuyệt đối; tăng **+18 lần** (+8,7%) |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện trên từng track nhãn cộng gộp qua 5 sequence. So sánh từng cặp hộp nhãn trên cùng frame cho thấy: v1 khớp nhưng v2 bỏ sót (`v1_only`) = **245** hộp; v2 khớp nhưng v1 bỏ sót (`v2_only`) = **0** hộp; cả hai bản cùng bỏ sót (`both_miss`) = **1133** hộp.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% | 98,7% | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% | 100,0% | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% | 86,4% | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% | 98,7% | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% | 98,8% | 9 | 41 |
| **Gộp (micro)** | **6816** | **5869** | **5683** | **83,4%** | **96,8%** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag | Chênh lệch Recall (v2 − v1) | Chênh lệch IDSW (v2 − v1) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% | 98,0% | 25 | 62 | −4,9 đpt (−81 TP) | +7 |
| sequence_02 | 1079 | 941 | 931 | 86,3% | 98,9% | 11 | 32 | −5,2 đpt (−56 TP) | +11 |
| sequence_03 | 1155 | 969 | 825 | 71,4% | 85,1% | 22 | 34 | −3,8 đpt (−44 TP) | +10 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% | 97,5% | 20 | 54 | −2,7 đpt (−39 TP) | +10 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% | 98,1% | 16 | 43 | −1,7 đpt (−25 TP) | +7 |
| **Gộp (micro)** | **6816** | **5673** | **5438** | **79,8%** | **95,9%** | **94** | **225** | **−3,6 đpt (−245 TP)** | **+45** |

Nhận xét nhanh theo sequence:
- Recall v2 giảm và IDSW v2 tăng **đồng loạt trên cả 5 sequence**, không cục bộ ở một sequence duy nhất (giảm mạnh nhất ở `sequence_02`: −5,2 đpt và `sequence_01`: −4,9 đpt; IDSW tăng mạnh nhất ở `sequence_02`: 0 → 11 và `sequence_03`/`sequence_04`: +10 mỗi sequence).
- Riêng `sequence_03` có Precision thấp bất thường ở **cả hai bản** (`86,4%` ở v1 với 137 FP; `85,1%` ở v2 với 144 FP), trong khi 4 sequence còn lại đều đạt `97,5%–100,0%` — dấu hiệu cần cắt lát theo thời gian ở chặng T3.

## Giao thức đã kiểm và phân tích độ nhạy

- **Ngưỡng IoU:** BEV IoU ≥ `0,3` (bỏ qua tọa độ `z` và chiều cao `h`).
- **Cách khớp:** Khớp tham lam (greedy) từng frame theo cặp có BEV IoU cao nhất trước; hòa thì ưu tiên theo chỉ số dòng nhãn rồi dự đoán.
- **Có xét class không:** Không (`class_agnostic = true`). Nếu siết kiểm tra đúng class trong số các cặp đã khớp: v1 có `41` cặp lệch class (`5642 / 6816 = 82,8%`), v2 có `81` cặp lệch class (`5357 / 6816 = 78,6%`, chênh lệch v2 − v1 nới rộng thành **−4,2 đpt**).
- **Cách gộp sequence:** Cộng gộp tử số và mẫu số 5 sequence rồi mới chia (micro-average). Nếu lấy trung bình cộng 5 sequence (macro-average): Recall v1 = `83,3%`, v2 = `79,7%` (−3,6 đpt); Precision v1 = `96,5%`, v2 = `95,5%` (−1,0 đpt) — xu hướng không đổi.
- **Khớp với số công bố:** Mọi chỉ số gộp và theo từng sequence của v1 và v2 đều khớp **100%** với `student_pack/model_report.json` (không có chênh lệch chưa giải thích được).

### Thử độ nhạy tham số giao thức

| Phép thử giao thức | Recall v1 (TP/GT) | Recall v2 (TP/GT) | Δ Recall | Prec v1 | Prec v2 | IDSW v1 → v2 | Frag v1 → v2 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- |
| Mặc định (`--iou 0.3`) | 83,4% (`5683/6816`) | 79,8% (`5438/6816`) | −3,6 đpt | 96,8% | 95,9% | 49 → 94 (+45) | 207 → 225 (+18) |
| Siết ngưỡng `--iou 0.5` | 82,1% (`5598/6816`) | 78,6% (`5359/6816`) | −3,5 đpt | 95,4% | 94,5% | 48 → 92 (+44) | 221 → 233 (+12) |
| Siết ngưỡng `--iou 0.7` | 70,3% (`4792/6816`) | 66,2% (`4509/6816`) | −4,2 đpt | 81,6% | 79,5% | 47 → 87 (+40) | 345 → 329 (−16) |
| Chỉ đếm IDSW liền kề (`--consecutive-idsw`) | 83,4% (`5683/6816`) | 79,8% (`5438/6816`) | −3,6 đpt | 96,8% | 95,9% | 27 → 51 (+24) | 207 → 225 (+18) |

Kết luận từ kiểm tra độ nhạy:
1. **Xu hướng suy giảm Recall của v2 bền vững với ngưỡng IoU:** dù đổi sang `0,5` (−3,5 đpt) hay `0,7` (−4,2 đpt), v2 vẫn kém v1 rõ rệt; mức giảm không phải do sai số định vị hộp sát ngưỡng `0,3`.
2. **Định nghĩa IDSW ảnh hưởng mạnh đến số tuyệt đối nhưng không đổi kết luận v2 kém hơn:** khi dùng `--consecutive-idsw`, IDSW giảm gần một nửa ở cả hai bản (v1: `49 → 27`, giảm `22`; v2: `94 → 51`, giảm `43`), cho thấy **45,7% (43/94)** số lần đổi ID của v2 xảy ra **sau các đoạn bị bỏ sót (miss/fragmentation) hoặc gián đoạn**, nhưng ngay cả trên frame liền kề thì IDSW của v2 vẫn gần gấp đôi v1 (`51` so với `27`, +88,9%).

# Báo cáo cá nhân · Day 28

- **MSSV:** 2A202604039
- **Họ và tên:** Hoàng Quốc Chung
- **Mã nhóm và vai trò:** `P3RIOD` (Nhóm P3riod) — **P1 · Trưởng đánh giá**

## Việc đã thực hiện

- **Chặng T2 (10–30′) — Tái lập số liệu:** Chạy `evalkit` tái lập toàn bộ chỉ số `v1` và `v2` (gộp 5 sequence và từng sequence), kiểm độ nhạy tham số (`--iou 0.5`, `--iou 0.7`, `--consecutive-idsw`, macro vs micro, class-aware). Kết quả lưu tại `ket-qua/metrics_repro.md`.
- **Chặng T3 (30–45′) — Cắt lát và phân tích theo thời gian:** Viết script cắt lát Recall `v1` vs `v2` theo khoảng cách, class 1–5, số điểm LiDAR (`< 8` vs `≥ 8`), khoảng đứt dữ liệu và vị trí frame; phân tích cụm lỗi đồng loạt và IDSW quanh khoảng đứt; phối hợp kiểm chéo và cập nhật cùng P2. Kết quả lưu tại `ket-qua/slices.md`.
- **Chặng T4 (45–90′) — Phân loại và phản biện chéo:** Hoàn thành phân loại 10 episode theo phân công (`#1–#6`, `#25–#28`: 7 `MDL`, 3 `SNS`, 10/10 bằng chứng có số, khớp 5/5 với phản biện của P4) gửi P2 hợp nhất vào `ket-qua/triage.json`; thực hiện phản biện chéo 5 episode của P2 (`#7–#9`, `#29–#30`), đề xuất chuyển ca thiếu nhãn hoàn toàn sang mục khuyến nghị T6.
- **Chặng T6 (110–135′) — Recall có trọng số theo class và trình bày:** Tính Recall có trọng số theo class cho `v1` và `v2` (cùng trọng số và phép khớp) kèm báo cáo IDSW riêng để P4 đưa vào `report/team/group_report.md`, đồng thời chuẩn bị nội dung trình bày Slide 2 và Slide 3 trong `ket-qua/present.pdf`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm chứng:** Tái lập bằng `python -m evalkit --metrics all [--v1]` khớp 100% số liệu đội mô hình công bố (`v1`: Recall `83,4%` [`5683/6816`], Precision `96,8%` [`5683/5869`], IDSW `49`, Frag `207`; `v2`: Recall `79,8%` [`5438/6816`], Precision `95,9%` [`5438/5673`], IDSW `94`, Frag `225`). Khi cắt lát đồng bộ trên cùng bộ nhãn và đối chiếu kiểm chéo với P2, nhóm phát hiện:
  - **Class 5** tụt từ `84,5% (441/522)` xuống `44,3% (231/522)` (−40,2 đpt, chiếm `210/245 = 85,7%` tổng TP mất đi); riêng hộp Class 5 có `≥ 8` điểm LiDAR vẫn tụt từ `94,5% (433/458)` xuống `49,1% (225/458)` (−45,4 đpt) trên cả 5 sequence.
  - Khi tính **Recall có trọng số theo class** (`1, 1, 1, 2, 3` ưu tiên đối tượng dễ tổn thương), mức suy giảm mở rộng hơn gấp đôi từ −3,6 đpt lên **−7,4 đpt** (`83,6% [7672/9180]` → `76,2% [6993/9180]`), trong khi IDSW (báo riêng) tăng gần gấp đôi `49 → 94` (+45 lần, chỉ `5/94` băng qua khoảng đứt).
  - Các gợi ý phân tích/tính toán hỗ trợ đều được nhóm kiểm chứng độc lập bằng script `evalkit` chạy trực tiếp trên dữ liệu và phản biện chéo giữa các thành viên (P2 kiểm lại `slices.md`, P4 phản biện 5/10 episode của P1).
- **Điều đã học:** Không thể tin một chỉ số gộp duy nhất (−3,6 đpt) hay gán nguyên nhân gốc hàng loạt theo loại lỗi. Cắt lát theo class × khoảng cách × mật độ điểm LiDAR và đối chiếu song song `v1` với `v2` giúp tách rạch ròi suy giảm của mô hình v2 (`MDL` trên Class 5 và tracker) khỏi lỗi nền chung của cả hai bản như cảm biến thưa điểm (`< 8` điểm LiDAR: `8,2%` vs `8,0%`, chiếm `71,9%` tổng hộp cả hai bản bỏ sót) hay lệch đồng bộ thời gian quanh khoảng đứt (`PRC` ở `sequence_03`, dịch `+1` frame tăng từ `9/118` lên `109/118` ở v2).

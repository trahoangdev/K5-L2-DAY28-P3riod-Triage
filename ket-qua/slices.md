# Cắt lát và phân tích theo thời gian — Nhóm P3riod (Mã nhóm: P3RIOD)

Mọi phép cắt lát dùng **cùng tập hộp nhãn `labels.csv` và cùng giao thức khớp** (`BEV IoU ≥ 0,3`, tham lam, không xét class) cho cả `v1` và `v2`. Một hộp nhãn được tính vào tử số khi `lab_match >= 0`. Các lát có mẫu số `b < 30` được ghi chú rõ là **ít mẫu**.

## 1. Bảng cắt lát tổng hợp (gộp 5 sequence, tổng mẫu số = 6816 hộp nhãn)

| Nhóm lát | Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch (v2 − v1) | Nhận xét |
| --- | --- | --- | --- | --- | ---: | --- |
| **Gộp** | Toàn bộ 5 sequence | Mọi hộp nhãn | 83,4% (`5683/6816`) | 79,8% (`5438/6816`) | −3,6 đpt (−245 TP) | `v1_only = 245`, `v2_only = 0`, `both_miss = 1133` |
| **Khoảng cách** | 0–10 m | `hypot(x, y) < 10 m` trong BEV | 92,3% (`492/533`) | 91,2% (`486/533`) | −1,1 đpt (−6 TP) | Cả hai bản đều cao ở rất gần |
| **Khoảng cách** | 10–20 m | `10 ≤ hypot(x, y) < 20 m` | 89,2% (`1044/1171`) | 80,8% (`946/1171`) | **−8,4 đpt (−98 TP)** | Suy giảm mạnh nhất theo khoảng cách |
| **Khoảng cách** | 20–30 m | `20 ≤ hypot(x, y) < 30 m` | 84,8% (`1077/1270`) | 79,1% (`1004/1270`) | **−5,7 đpt (−73 TP)** | Gộp `10–30 m` mất `171/245` (**69,8%**) tổng TP suy giảm |
| **Khoảng cách** | 30–50 m | `30 ≤ hypot(x, y) < 50 m` | 83,2% (`1985/2386`) | 80,4% (`1919/2386`) | −2,8 đpt (−66 TP) | Giảm nhẹ hơn dải `10–30 m` |
| **Khoảng cách** | ≥ 50 m | `hypot(x, y) ≥ 50 m` | 74,5% (`1085/1456`) | 74,4% (`1083/1456`) | −0,1 đpt (−2 TP) | Thấp ở **cả hai bản** (`both_miss = 371`), nghiêng SNS |
| **Class** | Class 1 | Nhãn `cls = 1` (trung vị `4,42×1,80×1,55 m` — ô tô con) | 82,8% (`3808/4597`) | 82,4% (`3787/4597`) | −0,5 đpt (−21 TP) | Gần như không đổi |
| **Class** | Class 2 | Nhãn `cls = 2` (trung vị `5,99×2,36×2,43 m` — xe tải nhỏ/van) | 91,0% (`202/222`) | 91,0% (`202/222`) | 0,0 đpt (0 TP) | Không cải thiện như tuyên bố "ổn định hơn ở xe lớn" |
| **Class** | Class 3 | Nhãn `cls = 3` (trung vị `12,00×2,90×3,23 m` — xe buýt/tải lớn) | 80,6% (`125/155`) | 80,6% (`125/155`) | 0,0 đpt (0 TP) | Không cải thiện so với v1 |
| **Class** | Class 4 | Nhãn `cls = 4` (trung vị `2,30×0,80×1,40 m` — xe hai bánh) | 83,9% (`1107/1320`) | 82,8% (`1093/1320`) | −1,1 đpt (−14 TP) | Giảm nhẹ |
| **Class** | **Class 5** | Nhãn `cls = 5` (trung vị `0,80×0,80×1,70 m` — người đi bộ / VRU) | **84,5% (`441/522`)** | **44,3% (`231/522`)** | **−40,2 đpt (−210 TP)** | **Lát làm đổi kết luận:** chiếm **85,7% (`210/245`)** toàn bộ TP suy giảm của v2 |
| **Điểm LiDAR** | 0 điểm | `n_points == 0` (`src=label` trong `support.csv`) | 7,1% (`46/649`) | 6,9% (`45/649`) | −0,2 đpt (−1 TP) | Rất thấp ở **cả hai bản** (`both_miss = 603`), nghiêng SNS/LBL |
| **Điểm LiDAR** | 1–7 điểm | `1 ≤ n_points < 8` (`src=label`) | 11,3% (`27/239`) | 10,9% (`26/239`) | −0,4 đpt (−1 TP) | Rất thấp ở **cả hai bản** (`both_miss = 212`), nghiêng SNS |
| **Điểm LiDAR** | **< 8 điểm LiDAR** | `n_points < 8` (`src=label`, gộp 0 và 1–7) | **8,2% (`73/888`)** | **8,0% (`71/888`)** | −0,2 đpt (−2 TP) | Chiếm **71,9% (`815/1133`)** tổng hộp cả hai bản bỏ sót; **không** giải thích mức tụt v1 → v2 |
| **Điểm LiDAR** | 8–19 điểm | `8 ≤ n_points < 20` (`src=label`) | 93,8% (`1010/1077`) | 91,5% (`985/1077`) | −2,3 đpt (−25 TP) | Bắt đầu tụt trên vật đủ điểm |
| **Điểm LiDAR** | 20–49 điểm | `20 ≤ n_points < 50` (`src=label`) | 91,5% (`1353/1479`) | 85,3% (`1262/1479`) | **−6,2 đpt (−91 TP)** | V2 bỏ sót mạnh dù điểm LiDAR dày |
| **Điểm LiDAR** | ≥ 50 điểm | `n_points ≥ 50` (`src=label`) | 96,3% (`3247/3372`) | 92,5% (`3120/3372`) | −3,8 đpt (−127 TP) | V2 mất 127 TP ngay trên vật cực rõ; gộp `≥ 8 điểm` chiếm **99,2% (`243/245`)** tổng TP suy giảm |
| **Khoảng đứt** | Gần khoảng đứt (±1 frame) | Frame nằm trong `±1` quanh `g` hoặc `g−1` (theo `evalkit`, với 12 gap ở seq 02–05) | 89,9% (`968/1077`) | 85,7% (`923/1077`) | −4,2 đpt (−45 TP) | Giảm mạnh hơn mức chung ở `seq03` (−6,8 đpt) và `seq04` (−7,3 đpt) |
| **Khoảng đứt** | Không gần khoảng đứt | Các frame còn lại (gồm toàn bộ `seq01` không có gap) | 82,2% (`4715/5739`) | 78,7% (`4515/5739`) | −3,5 đpt (−200 TP) | Suy giảm vẫn tồn tại rộng rãi ngoài vùng gap |
| **Vị trí sequence** | Đầu sequence (frame 0–19) | `0 ≤ frame ≤ 19` | 88,0% (`2427/2758`) | 83,8% (`2310/2758`) | −4,2 đpt (−117 TP) | Tỉ lệ `< 8 điểm` thấp (`222/2758 = 8,0%`) |
| **Vị trí sequence** | Giữa sequence (frame 20–39) | `20 ≤ frame ≤ 39` | 83,2% (`1808/2174`) | 79,2% (`1722/2174`) | −4,0 đpt (−86 TP) | Tỉ lệ `< 8 điểm` tăng lên `296/2174 (13,6%)` |
| **Vị trí sequence** | Cuối sequence (frame 40–59) | `40 ≤ frame ≤ 59` | 76,9% (`1448/1884`) | 74,6% (`1406/1884`) | −2,2 đpt (−42 TP) | Thấp ở **cả hai bản** do tỉ lệ `< 8 điểm` tăng vọt lên `370/1884 (19,6%)` |

### Lát giao chéo để kiểm tra giả thuyết (Class 5 × Khoảng cách & Class 5 × Điểm LiDAR)

| Lát giao chéo | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch | Ghi chú mẫu |
| --- | --- | --- | ---: | --- |
| Class 5 · `0–10 m` | 92,9% (`13/14`) | 92,9% (`13/14`) | 0,0 đpt | **ít mẫu (`b = 14 < 30`)** |
| Class 5 · `10–20 m` | **91,5% (`108/118`)** | **18,6% (`22/118`)** | **−72,9 đpt (−86 TP)** | Sụp đổ nghiêm trọng ngay ở tầm trung-gần |
| Class 5 · `20–30 m` | **90,7% (`88/97`)** | **19,6% (`19/97`)** | **−71,1 đpt (−69 TP)** | Mất gần 4/5 số hộp đã khớp ở v1 |
| Class 5 · `30–50 m` | 87,6% (`191/218`) | 62,4% (`136/218`) | −25,2 đpt (−55 TP) | Giảm mạnh |
| Class 5 · `≥ 50 m` | 54,7% (`41/75`) | 54,7% (`41/75`) | 0,0 đpt | Thấp ở cả hai bản do xa |
| Class 5 · `≥ 8 điểm LiDAR` | **94,5% (`433/458`)** | **49,1% (`225/458`)** | **−45,4 đpt (−208 TP)** | Giảm ở cả 5 sequence sau khi áp dụng đồng thời hai điều kiện. Xem bảng dưới. |
| Class 1–4 · `≥ 8 điểm LiDAR` | 94,6% (`5177/5470`) | 94,0% (`5142/5470`) | −0,6 đpt (−35 TP) | Rất ổn định giữa v1 và v2 |
| Class 2 · `< 8 điểm` / Class 3 · `< 8 điểm` | `1/10` (10,0%) / `0/20` (0,0%) | `1/10` (10,0%) / `0/20` (0,0%) | 0,0 đpt | **ít mẫu (`b = 10` và `b = 20 < 30`)** |

**Đối chiếu riêng class 5 với ít nhất 8 điểm LiDAR.** Mỗi dòng dùng cùng tập nhãn cho v1 và v2. Chênh lệch được tính trước khi làm tròn.

| Sequence | Recall v1 (TP/GT) | Recall v2 (TP/GT) | Δ điểm phần trăm |
| --- | ---: | ---: | ---: |
| 01 | 96,2% (128/133) | 42,9% (57/133) | −53,4 |
| 02 | 92,2% (94/102) | 42,2% (43/102) | −50,0 |
| 03 | 93,3% (70/75) | 45,3% (34/75) | −48,0 |
| 04 | 93,7% (59/63) | 44,4% (28/63) | −49,2 |
| 05 | 96,5% (82/85) | 74,1% (63/85) | −22,4 |
| **Gộp** | **94,5% (433/458)** | **49,1% (225/458)** | **−45,4** |

## 2. Phân tích theo thời gian và khoảng đứt dữ liệu

Các khoảng đứt dữ liệu (`ego["T"][k] is None`): `sequence_01`: không có; `sequence_02`: `[28, 49, 52]`; `sequence_03`: `[5, 21]`; `sequence_04`: `[4, 7]`; `sequence_05`: `[3, 20, 26, 29, 36]`.

### Các cụm lỗi đồng loạt trên nhiều track trong cùng các frame

| Sequence & đoạn frame | Vị trí so với khoảng đứt | Recall v1 (a/b) | Recall v2 (a/b) | FP v1 / FP v2 | Tỉ lệ `< 8` điểm (0 điểm) | Diễn giải sơ bộ (cần kiểm xác nhận tại T4) |
| --- | --- | --- | --- | --- | --- | --- |
| **`sequence_03`, f = 22–25** | **Ngay sau `gap = 21`** | **5,9% (`5/85`)** | **5,9% (`5/85`)** | **102 / 97** | **82,4% (`70/85`)** (`59` hộp 0 điểm) | **Cụm bất thường cực mạnh (nghiêng PRC):** đỉnh `f=22` có 67 track lỗi đồng thời (`33 miss + 34 fp` ở v2; `71` track ở v1). Riêng 4 frame này tạo ra **74,5% (`102/137`)** FP của v1 và **67,4% (`97/144`)** FP của v2 trên `seq03`. Khi loại 4 frame này, Precision `seq03` nhảy từ `86,4% → 96,1%` (`864/899`, v1) và `85,1% → 94,6%` (`820/867`, v2) — dấu hiệu cần kiểm tra đồng bộ thời gian. Phép thử bên dưới giúp kiểm tra giả thuyết này. |
| **`sequence_04`, f = 20–24** | Cách xa gap `[4, 7]` | 57,0% (`146/256`) | 52,7% (`135/256`) | 8 / 8 | **45,7% (`117/256`)** (`110` hộp 0 điểm) | **Cụm lỗi chung cả v1 và v2 (nghiêng SNS/che khuất):** 16–31 track `miss` đồng thời mỗi frame nhưng gần như không phát sinh FP cặp (`FP = 8`), gần nửa số hộp nhãn không có điểm LiDAR. |
| **`sequence_05`, f = 44–46** | Cách xa gap `[3,20,26,29,36]` | 52,0% (`53/102`) | 52,0% (`53/102`) | **0 / 0** | **52,0% (`53/102`)** (`49` hộp 0 điểm) | **Cụm ít điểm (nghiêng SNS).** Cả hai bản cùng bỏ sót 49 hộp. Khi đối chiếu cùng nhãn và frame, 42/49 hộp bị bỏ sót có 0 điểm. Có 7 hộp 0 điểm vẫn khớp và 7 hộp có điểm vẫn trượt. Cần kiểm thêm che khuất và độ chính xác của nhãn. |
| **`sequence_02`, f = 9–11** | Cách xa gap `[28, 49, 52]` | **91,7% (`100/109`)** | **77,1% (`84/109`)** | 0 / 1 | **5,5% (`6/109`)** (`0` hộp 0 điểm) | **Suy giảm ở v2 (nghiêng MDL).** Không có hộp rỗng, recall giảm 14,7 đpt. Ở hai frame khác (3 và 6), mỗi frame có 2 IDSW phía nhãn ở v2 và 0 ở v1. Nếu tính cả 2 sự kiện phía dự đoán thì có 4 sự kiện đổi ID mỗi frame ở v2. |

### Kiểm tra giả thuyết lệch thời gian ở sequence 03

Giữ nhãn ở frame f và lần lượt so với dự đoán ở f−1, f và f+1 trên tọa độ lưu sẵn. Giữ cách ghép tham lam và ngưỡng IoU 0,3. Bỏ frame biên và cửa sổ đi xuyên khoảng đứt. [Công cụ rà đồng bộ](../src/tinh-nang/kiem_tra_lech_frame.py) ưu tiên đoạn có ít nhất 3 frame liền nhau mà cùng một chiều dịch tăng ít nhất 2 TP và 30 điểm phần trăm recall mỗi frame ở cả hai bản.

| Phạm vi | Phiên bản | TP/GT với f−1 | TP/GT đúng f | TP/GT với f+1 |
| --- | --- | ---: | ---: | ---: |
| Cụm 22–25 trong bảng trên | v1 | 0/85 | 5/85 | 77/85 |
| Cụm 22–25 trong bảng trên | v2 | 0/85 | 5/85 | 76/85 |
| Toàn vùng cảnh báo 22–30 | v1 | 0/118 | 9/118 | 110/118 |
| Toàn vùng cảnh báo 22–30 | v2 | 0/118 | 9/118 | 109/118 |
| Ngoài vùng cảnh báo, đủ điều kiện | v1 | 280/861 | 690/861 | 289/861 |
| Ngoài vùng cảnh báo, đủ điều kiện | v2 | 276/861 | 656/861 | 285/861 |

Cụm 22–25 nằm trong vùng 22–30 nên chỉ dùng để đối chiếu, tránh cộng hai lần. Thử f+1 giúp tăng số khớp trong vùng cảnh báo nhưng làm giảm số khớp ở phần còn lại. Đây là dấu hiệu lệch cục bộ. Cần kiểm thời gian gốc của nhãn, cảm biến và dự đoán trước khi xác định nguồn lỗi. Giữ nguyên số đo chính thức tại f. Trong vùng 22–30, cả hai bản cùng đạt 9/118 nên đoạn này không đóng góp vào chênh lệch TP gộp.

### Tác động của khoảng đứt lên IDSW

- Trong tổng số **49 IDSW (v1)** và **94 IDSW (v2)**:
  - Số lần đổi ID băng qua một khoảng đứt dữ liệu (`last_f < gap <= f`): **v1 = 5/49 (10,2%)**, **v2 = 5/94 (5,3%)** (không hề tăng!).
  - Số lần đổi ID nằm trong vùng `±1` frame quanh khoảng đứt: **v1 = 6/49 (12,2%)**, **v2 = 9/94 (9,6%)**.
  - **89/94 (94,7%)** IDSW của v2 xảy ra **không băng qua khoảng đứt**; đặc biệt IDSW tăng mạnh ở `Class 1` (`39 → 66`, +27), `Class 4` (`2 → 11`, +9), `Class 5` (`0 → 7`, +7) và `Class 2` (`8 → 10`, +2).
- Như vậy, cụm nghi lệch thời gian xuất hiện sau một khoảng đứt. Số IDSW băng qua khoảng đứt giữ nguyên ở 5 lần mỗi bản. **Chênh lệch 45 IDSW nằm ở các lần đổi ID không băng qua khoảng đứt.**

## 3. Lát nào suy giảm nhiều nhất từ v1 sang v2? (Lát làm thay đổi kết luận)

- **Class 5 (đối tượng nhỏ `0,80 × 0,80 × 1,70 m` — người đi bộ / VRU)** là lát làm đảo ngược hoàn toàn kết luận từ con số gộp:
  - Con số gộp chỉ cho thấy recall giảm −3,6 đpt (`83,4% → 79,8%`), dễ bị đội mô hình xem là "giảm nhẹ" và đổ cho nhãn.
  - Khi cắt lát theo class và khoảng cách, **Class 5 tụt −40,2 đpt (`84,5% → 44,3%`, mất `210/245 = 85,7%` tổng TP suy giảm)**; riêng ở dải **`10–20 m`** tụt **−72,9 đpt (`91,5% → 18,6%`, `22/118`)** và **`20–30 m`** tụt **−71,1 đpt (`90,7% → 19,6%`, `19/97`)**.
  - Vì cả v1 và v2 cùng chấm trên **một bộ nhãn duy nhất**, và trên chính các hộp Class 5 có **≥ 8 điểm LiDAR** thì v1 đạt **94,5% (`433/458`)** trong khi v2 chỉ còn **49,1% (`225/458`)**, dữ liệu ủng hộ giả thuyết **v2 suy giảm khả năng phát hiện class 5 (MDL)**. Cần rà nhãn và ngưỡng lọc dự đoán trên cùng các hộp mất khớp trước khi phân bổ mức giảm theo nguyên nhân. Recall class 2 và 3 giữ nguyên, còn IDSW class 2 tăng từ 8 lên 10, nên chưa thấy bằng chứng v2 ổn định hơn ở hai lớp này.

## 4. Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

1. **Hộp nhãn `< 8` điểm LiDAR (`v1 = 8,2% [73/888]`, `v2 = 8,0% [71/888]`):** riêng nhóm `0 điểm LiDAR` chỉ đạt `7,1% (46/649)` ở v1 và `6,9% (45/649)` ở v2. Lát này chiếm tới **71,9% (`815/1133`)** tổng số hộp cả hai bản cùng bỏ sót — chủ yếu do giới hạn cảm biến/che khuất (**SNS**) hoặc hộp nhãn dư/nội suy không có điểm LiDAR (**LBL**).
2. **Khoảng cách xa `≥ 50 m` (`v1 = 74,5% [1085/1456]`, `v2 = 74,4% [1083/1456]`):** chênh giữa hai bản chỉ −0,1 đpt, `both_miss = 371` hộp. Cần đối chiếu mật độ điểm ở cùng cự ly để kiểm tra giả thuyết **SNS**.
3. **Đoạn cuối sequence `frame 40–59` (`v1 = 76,9% [1448/1884]`, `v2 = 74,6% [1406/1884]`):** recall nền thấp hơn đoạn đầu (`88,0%`) ở cả hai bản, đồng thời tỉ lệ hộp `< 8` điểm tăng từ `8,0%` (f 0–19) lên `19,6%` (f 40–59), gồm cả cụm mất điểm tại `sequence_05 (f=44–46)`.
4. **Cụm sau khoảng đứt `sequence_03`, `frame 22–25` (`v1 = 5,9% [5/85]`, `v2 = 5,9% [5/85]` kèm `102`/`97` FP):** cả hai bản sụp đổ giống hệt nhau ngay sau `gap = 21` — ưu tiên kiểm tra quy trình đồng bộ (**PRC**) qua timestamp của từng nguồn.

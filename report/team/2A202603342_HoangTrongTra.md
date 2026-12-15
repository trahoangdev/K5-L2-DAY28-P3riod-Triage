# Báo cáo cá nhân · Day 28

**Hoàng Trọng Trà** · MSSV 2A202603342 · Nhóm P3riod (`P3RIOD`) · P2, Trưởng phân loại

## Việc mình đã thực hiện

- **T2.** Mình tạo mẫu cố định của nhóm trong `ket-qua/sample40.json` bằng `python -m evalkit --sample P3RIOD`. Mình chạy riêng hàm lấy mẫu JavaScript trong `error_triage.html` trên dữ liệu giao diện và so với đầu ra Python. Cả 40 mã đều khác nhau và khớp theo đúng thứ tự.
- **T3.** Mình đối chiếu [số liệu của P1](../../ket-qua/metrics_repro.md) trên cùng 6.816 dòng nhãn. Trong [báo cáo cắt lát](../../ket-qua/slices.md), mình kiểm lại nhóm class 5 có ít nhất 8 điểm, phân biệt sự kiện đổi ID hai phía với IDSW và thử dịch thời gian ở cả 5 sequence.
- **T4.** Theo [phân công](../../TEAM.md), mình lập bản nháp cho 10 episode và chuẩn bị đối chứng độc lập cho 5 episode của P3. Sau khi nhận bản P3, mình đối chiếu lại và thống nhất 5/5 mã. Sau khi nhận bản P4 hiệu chỉnh, mình hợp nhất 40 mục vào `ket-qua/triage.json` theo thứ tự mẫu. Mình kiểm tra cả 40 mã đều khác nhau và từng mục đều có bằng chứng định lượng. Trong mẫu, nhóm gán 22 MDL, 12 SNS, 4 PRC và 2 LBL.
- **Bàn giao T4.** Hai tệp JSON có mã episode được giữ riêng cho [kênh nộp nội bộ của lớp](../../SUBMISSION.md).
- **Nâng cao.** Mình thử [công cụ rà lệch frame](../../src/tinh-nang/kiem_tra_lech_frame.py) trên cả hai phiên bản. Trong 266 frame đủ điều kiện, công cụ gợi ý xem lại 9 frame liên tiếp.

## Kiểm chứng và điều mình rút ra

**Hai bản cùng kém ở một đoạn có thể báo hiệu vấn đề đồng bộ.** Trong đoạn được cảnh báo, số khớp của v2 tăng từ 9/118 lên 109/118 khi mình giữ nhãn ở frame hiện tại và thử dự đoán của frame sau. Với v1, số khớp tăng từ 9/118 lên 110/118. Ở phần đối chứng cùng sequence, dịch như vậy làm v2 giảm từ 656/861 xuống 285/861. Mình sẽ kiểm nhật ký thời gian trước khi kết luận khâu nào bị lệch. Mình giữ nguyên giao thức tính điểm ban đầu.

**Lỗi chung và phần suy giảm cần được đo riêng.** Trong số 245 hộp v1 khớp nhưng v2 bỏ sót, có 210 hộp thuộc class 5. Cả hai bản đều khớp 9/118 ở đoạn nghi lệch thời gian. Vì vậy, đoạn này đáng kiểm tra nhưng không giải thích mức giảm TP giữa hai bản. Mẫu 40 ưu tiên 24 episode cấu trúc, nên tỷ lệ nguyên nhân trong mẫu cũng chưa cho biết mỗi nguyên nhân làm giảm bao nhiêu điểm recall.

**Hai tập bằng nhau về số lượng vẫn có thể khác thành phần.** Trong một đoạn 102 hộp nhãn, mình đếm được 49 hộp không có điểm và 49 hộp bị cả hai bản bỏ sót. Đối chiếu từng dòng chỉ thấy 42 hộp chung. Vì vậy, mình không dùng số hộp rỗng để thay cho số hộp bị bỏ sót.

Mình kiểm lại các gợi ý phân tích bằng cách đối chiếu kết quả lấy mẫu của Python và JavaScript, đếm trên cùng nhãn và frame, rồi thử cả hai chiều dịch trên đoạn đối chứng. Sự đồng thuận khi phản biện không thay thế việc kiểm tra LiDAR hay đối chiếu với nhãn chuẩn.

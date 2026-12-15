# Đề xuất tính năng CVAT · P3RIOD

Mình ưu tiên phát hiện lỗi có thể ảnh hưởng đồng thời nhiều track trước khi duyệt từng hộp. Các số liệu dưới đây tính từ giao thức gốc trên gói thực hành. Phép dịch thời gian chỉ dùng để kiểm tra giả thuyết.

| Tính năng | Vấn đề đã đo | Hành vi mong muốn | Ưu tiên và lý do | Cách đo trước và sau |
|---|---|---|---|---|
| Rà lệch thời gian | Sequence 03 có 9 frame liền nhau mà cả hai bản chỉ khớp 9/118 nhãn theo chỉ mục gốc. | Khi người kiểm tra chọn “Rà đồng bộ”, so khớp nhãn với dự đoán sớm hoặc muộn một frame. Liệt kê các đoạn có cùng chiều cải thiện ở cả hai bản. | Cao nhất vì sửa từng hộp có thể che khuất một lỗi đồng bộ chung. | Đếm số frame phải ưu tiên xem và thời gian tìm được đoạn bất thường. Đối chiếu timestamp độc lập. |
| So hai phiên bản trên cùng nhãn | Trong 5 sequence, class 5 chiếm 210/245 trường hợp v1 khớp rồi v2 trượt. | Chọn class để hiện riêng những hộp mất khớp, những hộp khớp lại và mẫu số của từng nhóm. | Cao vì số gộp che khuất mức suy giảm theo class. | Đo thời gian tìm lát giảm mạnh nhất và so số đếm với evalkit. |
| Xem độ phủ theo vùng | Ở sequence 05, frame 44–46 có 49/102 hộp rỗng và 49/102 hộp bị cả hai bản bỏ sót. Chỉ 42 hộp thuộc cả hai tập. | Chọn đoạn để xem tỷ lệ hộp rỗng theo vùng, giao với tập bỏ sót và so với hai đoạn kề. | Cao vì có thể nhầm thiếu tín hiệu với nhãn thừa. | Đo số đề xuất xóa bị rút sau đối chiếu và số phút kiểm tra một đoạn. |
| Phân biệt vi phạm ID hai phía | Trên 5 sequence, v2 có 143 sự kiện đổi ID hai phía, 124 episode và 94 IDSW theo giao thức. | Tách phía nhãn và dự đoán, hiện hai lần khớp kế tiếp và đánh dấu số frame trống giữa chúng. | Cao vì nhầm đơn vị sẽ làm sai báo cáo theo dõi. | So sai số của phép đếm IDSW với mốc 94 và thời gian truy vết. |
| Cảnh báo cụm nhiều track | Sequence 04 từ frame 21 đến 24 có 61 track nhãn bị bỏ sót ít nhất một lần, tổng cộng 105/213 hộp trượt ở v2. | Tô nổi các đoạn vượt ngưỡng tỷ lệ miss và cho phép chuyển giữa số track và số hộp. | Trung bình vì giúp chọn nơi cần kiểm tra trước. | So số phút và số lượt mở track để khoanh đúng đoạn trước và sau. |

## Bản thử nghiệm đã chạy

[Kiểm tra lệch frame](../src/tinh-nang/kiem_tra_lech_frame.py) mở rộng evalkit bằng một lệnh cục bộ. Công cụ chỉ đọc, chưa tích hợp nút vào giao diện CVAT và chưa tự xác minh timestamp.

Từ thư mục gốc dự án, với môi trường lab đã cài NumPy, chạy

```sh
python -X utf8 -B src/tinh-nang/kiem_tra_lech_frame.py
```

- Giữ nhãn ở f, so dự đoán tại f−1, f và f+1. Loại frame biên và cửa sổ xuyên qua khoảng đứt. Cả hai phiên bản phải cùng tăng ít nhất 2 TP và 30 điểm phần trăm recall theo cùng chiều trong tối thiểu 3 frame liên tiếp.
- Trên 300 frame, 266 frame có đủ hai phía. Công cụ khoanh **9/266 frame (3,4%)** cần ưu tiên kiểm tra. 34 frame bị loại vẫn cần được xem riêng. Chưa đo thời gian tiết kiệm hay độ chính xác của cảnh báo.
- Ở sequence 03, trong [vùng cảnh báo 22–30](slices.md), dùng dự đoán f+1 đưa số khớp v1 từ 9 lên 110 và v2 từ 9 lên 109 trên 118 nhãn. Ngoài vùng đó, cùng phép dịch làm số khớp v2 giảm từ 656 xuống 285 trên 861 nhãn. Đề xuất kiểm tra ghép timestamp trước khi sửa nhãn.
- Khi demo, chạy lệnh trên, chỉ hai hàng được cảnh báo, so với hai hàng đối chứng và nêu giới hạn. Dự kiến 60–90 giây. Chưa trình diễn trước lớp.

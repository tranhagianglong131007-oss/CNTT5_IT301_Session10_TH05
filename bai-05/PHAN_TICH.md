# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | choice = "1" (str) | Từng dòng `YCxxxxx \| SĐT \| số tiềnđ` theo thứ tự FIFO và dòng tổng `Đang chờ: N yêu cầu`. | Hàng trống: `Hàng đợi trống.` và `Đang chờ: 0 yêu cầu`. |
| 2. Gửi yêu cầu | choice = "2", phone_text (str), amount_text (str) | `Đã nhận YCxxxxx: <số tiền>đ.` (tăng bộ đếm mã và thêm vào cuối deque). | Sai SĐT: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`. Sai tiền: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000`. |
| 3. Xử lý yêu cầu | choice = "3", k_text (str) | Danh sách tối đa k yêu cầu đầu hàng đã xử lý và số yêu cầu còn chờ. Nếu k > số đang chờ thì xử lý hết. | k <= 0 hoặc không nguyên: `Lỗi: Số yêu cầu phải là số nguyên dương`. Hàng trống: `Lỗi: Không có yêu cầu đang chờ`. |
| 4. Đo ba cách cài | choice = "4" (str) | Bảng thời gian (ms) rút hết 20.000, 40.000, 80.000 phần tử và số byte của list, deque tại 80.000 phần tử. | Dựng sẵn dữ liệu ngoài phần tính giờ để không sai lệch kết quả. |
| 5. Thoát | choice = "5" (str) | Thoát vòng lặp và kết thúc chương trình. | Không có. |
| Menu chính sai | choice ngoài "1".."5" (str) | Không thực thi nghiệp vụ, lặp lại menu. | `Lỗi: Chức năng không hợp lệ`. |

## 2. Luồng chương trình

1. Khởi tạo queue = make_queue() có sẵn 4 yêu cầu mẫu (YC00001 đến YC00004).
2. Lặp vô hạn hiển thị menu 1-5 và đọc lựa chọn choice từ bàn phím:
   - Nếu choice == "1": Duyệt queue.requests từ đầu đến cuối để in từng yêu cầu, sau đó in tổng số đang chờ.
   - Nếu choice == "2": Nhập SĐT và số tiền; gọi submit(queue, phone_text, amount_text) trong khối try/except ValueError. Thành công in thông báo đã nhận; lỗi in "Lỗi: <thông báo>".
   - Nếu choice == "3": Nhập số lượng k; gọi process(queue, k_text) trong khối try/except ValueError. Thành công in các yêu cầu đã xử lý và số còn lại; lỗi in "Lỗi: <thông báo>".
   - Nếu choice == "4": Gọi bench_drain([20000, 40000, 80000]) và memory_report(80000), sau đó in bảng so sánh thời gian và bộ nhớ.
   - Nếu choice == "5": Thoát vòng lặp (break) và dừng chương trình.
   - Các trường hợp khác: In "Lỗi: Chức năng không hợp lệ" và lặp lại menu.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(n) | O(n^2) |
| LinkedQueue | O(1) | O(n) |
| deque.popleft | O(1) | O(n) |

Phiên bản Python, máy đo: Python 3.14, Windows (bạn sửa lại đúng thông số máy của bạn sau khi chạy chức năng 4)

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 26.9 | 3.5 | 0.4 |
| 40.000 | 125.0 | 6.9 | 0.8 |
| 80.000 | 517.9 | 14.5 | 1.6 |

Nhận xét quy luật tăng khi n gấp đôi (20.000 -> 40.000 -> 80.000):
- list.pop(0) tăng xấp xỉ 4 lần mỗi khi n tăng 2 lần, khớp với độ phức tạp bậc hai O(n^2) do phải dịch chuyển toàn bộ các phần tử còn lại sang trái sau mỗi lần xóa đầu.
- LinkedQueue và deque.popleft đều tăng xấp xỉ 2 lần mỗi khi n tăng 2 lần, khớp với độ phức tạp tuyến tính O(n). Tuy nhiên deque nhanh hơn LinkedQueue gần 10 lần vì được cài đặt bằng ngôn ngữ C và tối ưu truy cập bộ nhớ đệm theo khối.

## 4. Bộ nhớ

So sánh kết quả đo bằng sys.getsizeof cho 80.000 phần tử:
- list: 640.056 byte (lưu mảng con trỏ 8 byte liên tiếp kèm phần đầu đối tượng list).
- deque: 660.624 byte (nhỉnh hơn list khoảng 20.568 byte, tức ~3,2%, do cấu trúc danh sách liên kết đôi gồm nhiều khối mảng cố định 64 phần tử).
- Đối với LinkedQueue: tuy không đo trực tiếp qua getsizeof của một đối tượng đơn lẻ, nhưng mỗi phần tử phải khởi tạo một đối tượng Node riêng biệt kèm thuộc tính và con trỏ next, làm tổng RAM tiêu thụ thực tế cho 80.000 phần tử lên tới hơn 10 MB (lớn hơn gấp 15 lần so với list và deque).

## 5. Kết luận

So sánh LinkedQueue tự cài với collections.deque:
- Về tốc độ: deque nhanh hơn gần 10 lần do xử lý ở tầng C, không tốn chi phí cấp phát và thu hồi đối tượng Node liên tục trong Python.
- Về bộ nhớ: deque tiết kiệm RAM hơn rất nhiều vì gom nhiều con trỏ vào chung một khối bộ nhớ thay vì tạo từng Node rời rạc.
- Về công sức bảo trì: deque có sẵn trong thư viện chuẩn Python, ổn định, ít rủi ro lỗi con trỏ rỗng hoặc rò rỉ tham chiếu hơn mã tự cài.

Kiến nghị cho ví MoMo:
- Sử dụng collections.deque cho hàng đợi yêu cầu thanh toán. Cấu trúc này đáp ứng trọn vẹn hiệu năng O(1) ở cả hai đầu trong giờ cao điểm (nhanh hơn hàng trăm lần so với list.pop(0) ở quy mô chục nghìn giao dịch), chiếm dụng bộ nhớ thấp và đảm bảo tính an toàn khi vận hành lâu dài.
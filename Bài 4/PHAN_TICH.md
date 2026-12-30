# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không | <số>. <tên>: <n> bưu phẩm | Bưu cục rỗng: 0 bưu phẩm |
| 2. Nhận bưu phẩm | số bưu cục, mã, giờ (chuỗi) | Đã nhận <mã> tại bưu cục <tên> | Lỗi theo thứ tự ở dưới; có lỗi thì dữ liệu không đổi |
| 3. Xem bảng kê chung | Không | <stt>. <giờ> \| <mã>, rồi Tổng <n> bưu phẩm, <c> phép so sánh | Cùng giờ: bưu cục đứng trước đi trước. Không có bưu phẩm: Tổng 0 bưu phẩm, 0 phép so sánh. Không sửa danh sách bưu cục |
| 4. Khung giờ | giờ bắt đầu, giờ kết thúc (chuỗi) | Các dòng có giờ trong đoạn [bắt đầu, kết thúc] | Giờ phải có dạng HH:MM từ 06:00 đến 21:00; Giờ bắt đầu không được muộn hơn giờ kết thúc; Không có bưu phẩm trong khung giờ này |
| 5. Thoát | Không | Tạm biệt! | Chọn ngoài 1-5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
offices = make_offices()
LẶP:
    in menu, đọc lựa chọn
    THỬ:
        1: in tên và số bưu phẩm từng bưu cục
        2: đọc bưu cục, mã, giờ -> add_parcel -> in xác nhận
        3: merge_all -> in bảng kê và dòng tổng
        4: đọc hai giờ -> in_window -> in kết quả
        5: in "Tạm biệt!", thoát vòng lặp
        khác: báo lựa chọn không hợp lệ
    NẾU ValueError: in "Lỗi: <thông báo>", quay lại menu

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay
Các bước của merge_all:
1. Đặt result = [], total = 0.
2. Lấy từng bưu cục theo thứ tự trong danh sách.
3. result, count = merge_two(result, danh sách bưu cục); cộng count vào total.
4. Hết bưu cục thì trả (result, total).
merge_two: dùng hai chỉ số i, j. Khi cả hai list còn phần tử: so sánh giờ (đếm 1), nếu left[i] <= right[j] thì lấy bên trái, ngược lại lấy bên phải. Một bên hết thì chép phần còn lại.

## 4. Quy định cùng giờ
- Trong merge_two, điều kiện <= làm phần tử bên trái được lấy trước khi hai giờ bằng nhau. Nếu dùng < thì bên phải sẽ chen lên trước.
- merge_all trộn theo thứ tự danh sách, nên left luôn chứa các bưu cục đứng trước, right là bưu cục đứng sau. Vì vậy cùng giờ thì bưu cục đứng trước đi trước.
- Các bưu phẩm cùng giờ trong một bưu cục giữ nguyên thứ tự nhận (trộn ổn định).
- Kết quả chỉ phụ thuộc dữ liệu vào, nên các lần in giống nhau, đối soát không bị lệch.

## 5. Chi phí khi có k bưu cục
Giả sử mỗi bưu cục có m bưu phẩm. Ở lần trộn thứ i, kết quả mới có i·m phần tử, tất cả đều được chép. Tổng số phần tử được chép:
m·(1 + 2 + ... + k) = m·k·(k + 1)/2 ≈ k²·m/2
Với k = 20, m = 2000: 420.000 lượt chép.
Cách tốn ít hơn (chỉ mô tả):** trộn theo từng cặp bưu cục kề nhau (1 với 2, 3 với 4, ...), bưu cục lẻ cuối được giữ sang vòng sau; lặp lại đến khi còn một list. Mỗi vòng chép nhiều nhất k·m phần tử và có ⌈log₂k⌉ vòng, nên chi phí cỡ k·m·log₂k (với số liệu trên: không quá 200.000). Vì chỉ ghép các nhóm kề nhau và nhóm đứng trước luôn ở bên trái, quy định cùng giờ vẫn đúng.
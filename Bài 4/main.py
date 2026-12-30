"""Chương trình menu dòng lệnh bảng kê bưu phẩm Viettel Post. Chạy: python main.py"""
from bang_ke import make_offices, add_parcel, merge_all, in_window


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL POST - BẢNG KÊ BƯU PHẨM =====")
    print("1. Xem các bưu cục")
    print("2. Nhận bưu phẩm")
    print("3. Xem bảng kê chung")
    print("4. Xem bưu phẩm trong khung giờ")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. 06:55 | VP1003"."""
    for k, (time, code) in enumerate(rows, 1):
        print("%d. %s | %s" % (k, time, code))


def view_offices(offices):
    for number, (name, parcels) in enumerate(offices, 1):
        print("%d. %s: %d bưu phẩm" % (number, name, len(parcels)))


def receive_parcel(offices):
    office_text = input('Bưu cục số: ')
    code = input('Mã bưu phẩm: ')
    time_text = input('Giờ nhận (HH:MM): ')
    new_code, name = add_parcel(offices, office_text, code, time_text)
    print('Đã nhận %s tại bưu cục %s' % (new_code, name))


def view_manifest(offices):
    rows, count = merge_all(offices)
    show_rows(rows)
    print('Tổng %d bưu phẩm, %d phép so sánh' % (len(rows), count))


def view_window(offices):
    start_text = input('Từ giờ (HH:MM): ')
    end_text = input('Đến giờ (HH:MM): ')
    rows = in_window(offices, start_text, end_text)
    if rows:
        show_rows(rows)
    else:
        print('Không có bưu phẩm trong khung giờ này')


def exit_program():
    print('Tạm biệt!')
    

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    offices = make_offices()
    while True:
        show_menu()
        try:
            choice = input('Chọn chức năng (1-5): ').strip()
            if choice == '1':
                view_offices(offices)
            elif choice == '2':
                receive_parcel(offices)
            elif choice == '3':
                view_manifest(offices)
            elif choice == '4':
                view_window(offices)
            elif choice == '5':
                exit_program()
                break
            else:
                print('Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.')

        except ValueError as error:
            print('Lỗi: %s' % error)
        except (EOFError, KeyboardInterrupt):
            print()
            exit_program()
            break


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                if not queue.requests:
                    print("Hàng đợi trống.")
                else:
                    for code, phone, amount in queue.requests:
                        print(f"{code} | {phone} | {money(amount)}")
                print(f"Đang chờ: {len(queue.requests)} yêu cầu")

            case "2":
                phone_text = input("Số điện thoại: ")
                amount_text = input("Số tiền: ")
                try:
                    code, _, amount = submit(queue, phone_text, amount_text)
                    print(f"Đã nhận {code}: {money(amount)}.")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            case "3":
                k_text = input("Số yêu cầu cần xử lý: ")
                try:
                    done_list = process(queue, k_text)
                    for code, _, amount in done_list:
                        print(f"Đã xử lý {code}: {money(amount)}.")
                    print(f"Còn chờ: {len(queue.requests)} yêu cầu")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            case "4":
                rows = bench_drain(SIZES)
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in rows:
                    print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
                last_n = SIZES[-1]
                mem_list, mem_deque = memory_report(last_n)
                print(
                    f"{last_n} phần tử: list {mem_list} byte, deque {mem_deque} byte")

            case "5":
                print("MoMo cảm ơn bạn!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

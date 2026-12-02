"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt)
    if not text.isdigit():
        raise ValueError(message)
    value = int(text)
    if not low <= value <= high:
        raise ValueError(message)
    return value


def main():
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Nhập lựa chọn: ")

        if choice == "1":
            print("Nhập tiền gửi và lãi suất")
            try:
                principal = parse_money(input("Số tiền gửi (đồng): "))
                rate_bp = parse_rate(input("Lãi suất (%/năm): "))
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp // 100}.{rate_bp % 100:02d}%/năm.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    months = read_count(
                        "Số tháng: ",
                        1,
                        600,
                        "Số tháng phải là số nguyên từ 1 đến 600",
                    )
                    print(f"Sau {months} tháng: {money(balance_after(principal, rate_bp, months))}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

        elif choice == "3":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    target = parse_money(input("Số tiền mục tiêu (đồng): "))
                    months = months_to_reach(principal, rate_bp, target)
                    print(f"Cần {months} tháng để đạt {money(target)}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

        elif choice == "4":
            if principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            else:
                try:
                    years = read_count(
                        "Số năm: ",
                        1,
                        50,
                        "Số năm phải là số nguyên từ 1 đến 50",
                    )
                    balances = yearly_table(principal, rate_bp, years)
                    for year, balance in enumerate(balances, start=1):
                        print(f"Năm {year}: {money(balance)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

if __name__ == "__main__":
    main()

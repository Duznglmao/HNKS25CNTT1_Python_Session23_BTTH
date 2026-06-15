from datetime import datetime


def check_duplicate_id(employee_id, attendance_book) -> bool:
    """Kiểm tra xem mã nhân viên đã tồn tại trong danh sách chưa"""
    for employee in attendance_book:
        if employee["id"] == employee_id:
            return True
    return False


def clock_in(attendance_book) -> None:
    """Thêm nhân viên mới và ghi nhận giờ chấm công vào"""
    print("\n--- CHẤM CÔNG VÀO ---")

    employee_id = input("Nhập mã nhân viên: ").strip().upper()

    if check_duplicate_id(employee_id, attendance_book):
        print("Mã nhân viên đã tồn tại!")
        return

    employee_name = input("Nhập tên nhân viên: ").strip()

    while True:
        try:
            clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()
            datetime.strptime(clock_in_time, "%H:%M")
            break
        except ValueError:
            print("Sai định dạng giờ. Vui lòng nhập HH:MM")

    attendance_book.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (clock_in_time, None),
        }
    )

    print(f"Thành công: Đã ghi nhận {employee_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book) -> None:
    """Ghi nhận giờ chấm công ra cho nhân viên."""
    print("\n--- CHẤM CÔNG RA ---")

    employee_id = input("Nhập mã nhân viên: ").strip().upper()

    employee = None
    for item in attendance_book:
        if item["id"] == employee_id:
            employee = item
            break

    if employee is None:
        print("Không tìm thấy nhân viên.")
        return

    while True:
        try:
            clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()
            datetime.strptime(clock_out_time, "%H:%M")
            break
        except ValueError:
            print("Sai định dạng giờ. Vui lòng nhập HH:MM")

    old_clock_in = employee["times"][0]
    employee["times"] = (old_clock_in, clock_out_time)

    print(f"Đã ghi nhận giờ ra cho {employee_id}.")

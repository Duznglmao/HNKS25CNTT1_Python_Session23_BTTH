from tabulate import tabulate


def display_records(attendance_book) -> None:
    """Hiển thị bảng chấm """
    if not attendance_book:
        print("Chưa có dữ liệu chấm công.")
        return

    table_data = []

    for employee in attendance_book:
        clock_out = employee["times"][1] if employee["times"][1] else "[Đang làm việc]"

        table_data.append([
            employee["id"],
            employee["name"],
            employee["times"][0],
            clock_out,
        ])

    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_data, headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], tablefmt="grid"))

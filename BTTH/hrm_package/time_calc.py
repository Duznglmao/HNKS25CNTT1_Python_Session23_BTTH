from datetime import datetime


def evaluate_flex_time(attendance_book) -> None:
    """Đánh giá vi phạm flex-time cho tất cả nhân viên"""
    print("\n--- ĐÁNH GIÁ FLEX-TIME ---")

    late_limit = datetime.strptime("10:00", "%H:%M")

    for employee in attendance_book:
        clock_in = employee["times"][0]
        clock_out = employee["times"][1]

        if clock_out is None:
            print(f"{employee['id']} - Đang làm việc.")
            continue

        clock_in_dt = datetime.strptime(clock_in, "%H:%M")
        clock_out_dt = datetime.strptime(clock_out, "%H:%M")

        if clock_in_dt > late_limit:
            print(f"{employee['id']} - Vi phạm: Đến muộn quá 90 phút.")
            continue

        time_diff = clock_out_dt - clock_in_dt
        working_hours = time_diff.total_seconds() / 3600

        if working_hours < 9:
            print(f"{employee['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{employee['id']} - Hợp lệ: Hoàn thành ca làm việc.")

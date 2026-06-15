from datetime import datetime

def evaluate_flex_time(attendances):
    if not attendances:
        print("Danh sách nhân viên hiện đang trống")
        return

    for attendance in attendances:
        check_in = attendance["times"][0]
        check_out = attendance["times"][1]

        if check_out is None:
            continue

        check_in_time = datetime.strptime(check_in, "%H:%M")
        check_out_time = datetime.strptime(check_out, "%H:%M")

        if check_in_time > datetime.strptime("10:00", "%H:%M"):
            print(f"{attendance['id']} - Vi phạm: Đến muộn quá 90 phút.")
            continue
        
        work_hours = (check_out_time - check_in_time).total_seconds() / 3600
        if work_hours < 9:
            print(f"{attendance['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{attendance['id']} - Hợp lệ: Hoàn thành ca làm việc.")
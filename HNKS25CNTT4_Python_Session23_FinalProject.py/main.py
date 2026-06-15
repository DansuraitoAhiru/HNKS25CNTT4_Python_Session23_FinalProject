from hrm_package.ui_display import display_records as display_shifts
from hrm_package.attendance_logic import clock_in as check_in_shifts, clock_out as check_out_shifts
from hrm_package.time_calc import evaluate_flex_time as evaluate_shifts

attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)}, # Đang làm việc, chưa chấm công ra
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

while True:
    choice = input('''
=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===
1. Xem bảng chấm công ngày
2. Chấm công Vào (Clock-in)
3. Chấm công Ra (Clock-out)
4. Đánh giá vi phạm
5. Thoát chương trình 
================================================= 
Chọn chức năng (1-5): ''').strip()
    
    match choice:
        case "1":
            display_shifts(attendance_book)

        case "2":
            check_in_shifts(attendance_book)

        case "3":
            check_out_shifts(attendance_book)

        case "4":
            evaluate_shifts(attendance_book)

        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1-5")

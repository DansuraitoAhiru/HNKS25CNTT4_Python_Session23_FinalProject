from tabulate import tabulate

def display_records(attendances):
    if not attendances:
        print("Danh sách nhân viên hiện đang trống")
        return

    table = []
    for attendance in attendances:
        table.append({
            1: attendance['id'],
            2: attendance['name'],
            3: attendance['times'][0],
            4: attendance['times'][1] if attendance['times'][1] else "[Đang làm việc]"
        })

    display = tabulate(table,
                     headers = {1: "Mã NV", 2: "Tên Nhân Viên", 3: "Giờ vào", 4: "Giờ ra"},
                     tablefmt="github")
    
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(display)
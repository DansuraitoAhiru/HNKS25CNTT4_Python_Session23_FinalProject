def check_id(attendances, emp_id):
    for attendance in attendances:
        if attendance['id'] == emp_id:
            return attendance
    return None


def check_space(message):
    while True:
        info = input(message).strip()

        if info == "":
            print("Không được để trống")
            continue
        break
    return info


def clock_in(attendances):
    if not attendances:
        print("Danh sách nhân viên hiện đang trống")
        return
    
    while True:
        new_id = check_space("Nhập mã nhân viên: ").upper()

        if check_id(attendances, new_id):
            print("Mã nhân viên đã tồn tại")
            continue
        break

    name = check_space("Nhập tên nhân viên: ").title()
    enter_time = check_space("Nhập giờ vào (HH:MM): ")

    new_attendance = {
        "id": new_id,
        "name": name,
        "times": (enter_time, None)
    }

    attendances.append(new_attendance)
    print(f"Thành công: Đã ghi nhận {new_id} chấm công vào lúc {enter_time}!")


def clock_out(attendances):
    if not attendances:
        print("Danh sách nhân viên hiện đang trống")
        return
    
    update_id = check_space("Nhập mã nhân viên: ").upper()

    attendence = check_id(attendances, update_id)
    if not attendence:
        print(f"Không tìm thấy nhân viên mã {update_id}")
        return
    
    out_time = check_space("Nhập giờ ra (HH:MM): ")
    new_times = (attendence['times'][0], out_time)
    attendence['times'] = new_times
    print(f"Thành công: Đã ghi nhận {update_id} chấm công ra lúc {out_time}!")
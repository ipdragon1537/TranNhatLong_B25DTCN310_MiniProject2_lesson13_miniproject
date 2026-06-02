parking_lot = []
next_id = 1
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BÃI XE =====")
    print("1. Check-in")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out")
    print("5. Thoát")
    try:
        choice = int(input("Nhập lựa chọn: "))
    except:
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue
    if choice == 1:
        plate = input("Nhập biển số: ")
        if plate == "":
            print("[Lỗi]: Biển số không được để trống!")
            continue
        duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                duplicate = True
                break
        if duplicate:
            print("ERR-01: [Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            continue
        while True:
            try:
                vehicle_type = int(
                    input("Nhập loại xe (1: Xe máy, 2: Ô tô): "))
                if vehicle_type == 1 or vehicle_type == 2:
                    break
                print("ERR-02: [Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
            except:
                print("ERR-02: [Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
        while True:
            try:
                entry_time = int(input("Nhập giờ vào (0-24): "))
                if 0 <= entry_time <= 24:
                    break
                print("[Lỗi]: Giờ vào phải từ 0 đến 24!")
            except:
                print("[Lỗi]: Giờ vào phải là số!")
        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }
        parking_lot.append(vehicle)
        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")
        next_id += 1
    elif choice == 2:
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
        else:
            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<15}"
                f"{'LOẠI XE':<12}"
                f"{'GIỜ VÀO':<10}"
            )
            for vehicle in parking_lot:
                vehicle_name = "Xe máy"
                if vehicle["type"] == 2:
                    vehicle_name = "Ô tô"
                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<15}"
                    f"{vehicle_name:<12}"
                    f"{vehicle['entry_time']:<10}")
    elif choice == 3:
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
            continue
        plate = input("Nhập biển số cần tìm: ")
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True
                vehicle_name = "Xe máy"
                if vehicle["type"] == 2:
                    vehicle_name = "Ô tô"
                print("\n===== THÔNG TIN XE =====")
                print(f"ID: {vehicle['id']}")
                print(f"Biển số: {vehicle['plate']}")
                print(f"Loại xe: {vehicle_name}")
                print(f"Giờ vào: {vehicle['entry_time']}")
                break
        if found == False:
            print(f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
    elif choice == 4:
        if len(parking_lot) == 0:
            print("[Bãi xe hiện đang trống]")
            continue
        plate = input("Nhập biển số cần check-out: ")
        found = False
        for vehicle in parking_lot:
            if vehicle["plate"] == plate:
                found = True
                while True:
                    try:
                        exit_time = int(input("Nhập giờ ra (0-24): "))
                        if exit_time < 0 or exit_time > 24:
                            print("[Lỗi]: Giờ ra phải từ 0 đến 24!")
                            continue
                        if exit_time >= vehicle["entry_time"]:
                            break
                        print("ERR-03: [Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                    except:
                        print("[Lỗi]: Giờ ra phải là số!")
                duration = (exit_time - vehicle["entry_time"])
                if vehicle["type"] == 1:
                    fee = duration * 5000
                else:
                    fee = duration * 10000
                print("\n===== THANH TOÁN =====")
                print(f"Biển số: {plate}")
                print(f"Số giờ gửi: {duration}")
                print(f"Phí gửi xe: {fee} VNĐ")
                parking_lot.remove(vehicle)
                print(f"[Thành công]: Xe {plate} đã check-out khỏi bãi.")
                break
        if found == False:
            print(f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
    elif choice == 5:
        print("Đã thoát chương trình.")
        break
    else:
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
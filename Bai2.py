accounts = [
    {"id": "STK001", "name": "Nguyen Van A", "balance": 50000000, "term": 12, "interest_rate": 0.05, "status": "active"},
    {"id": "STK002", "name": "Tran Thi Binh", "balance": 30000000, "term": 6, "interest_rate": 0.045, "status": "active"}
]

choice = 0
while choice != 7:
    print("======= HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =======")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    while True:
        choice = input("Nhập lựa chọn (1-7): ").strip()
        if choice.isdecimal():
            choice = int(choice)
            if choice < 1 or choice > 7:
                print("Nhập từ 1 --> 7")
                continue
        else:
            print("Nhập từ 1 --> 7")
            continue
        break

    match choice:
        case 1:
            print("1. Danh sách sổ tiết kiệm")
            if len(accounts):
                print("Danh sách sổ tiết kiệm:")
                for acc in accounts:
                    print(f"Mã sổ: {acc['id']} | Khách hàng: {acc['name']} | Số tiền gửi: {acc['balance']:,} VND | Kỳ hạn: {acc['term']} tháng | Lãi suất: {acc['interest_rate']*100:.2f}%/năm | Trạng thái: {acc['status']}")
            else:
                print("[Thông báo] Hiện chưa có sổ tiết kiệm nào!")

        case 2:
            print("2. Mở sổ tiết kiệm mới")
            name = input("Nhập tên khách hàng: ").strip()
            if len(name) == 0:
                print("Tên không được để trống!")
                continue

            while True:
                balance = input("Nhập số tiền gửi ban đầu (VND): ").strip()
                if balance.isdecimal():
                    balance = int(balance)
                    if balance <= 0:
                        print("Số tiền phải > 0!")
                        continue
                else:
                    print("Số tiền phải là số nguyên!")
                    continue
                break

            while True:
                interest_rate = input("Nhập lãi suất (%): ").strip()
                if interest_rate.replace('.', '', 1).isdigit():
                    interest_rate = float(interest_rate)
                    if interest_rate <= 0:
                        print("Lãi suất phải > 0!")
                        continue
                else:
                    print("Lãi suất phải là số!")
                    continue
                break

            while True:
                term = input("Nhập kỳ hạn (tháng): ").strip()
                if term.isdecimal():
                    term = int(term)
                    if term <= 0:
                        print("Kỳ hạn phải > 0!")
                        continue
                else:
                    print("Kỳ hạn phải là số nguyên!")
                    continue
                break

            new_id = f"STK{len(accounts)+1:03d}"
            accounts.append({"id": new_id, "name": name, "balance": balance, "term": term, "interest_rate": interest_rate/100, "status": "active"})
            print("Mở sổ tiết kiệm thành công!")

        case 3:
            print("3. Cập nhật thông tin sổ tiết kiệm")
            acc_id = input("Nhập mã sổ cần cập nhật: ").strip().upper()
            found = None
            for acc in accounts:
                if acc["id"] == acc_id:
                    found = acc
                    break
            if not found:
                print("Không tìm thấy mã sổ!")
                continue

            while True:
                new_rate = input("Nhập lãi suất mới (%): ").strip()
                if new_rate.replace('.', '', 1).isdigit():
                    new_rate = float(new_rate)
                    if new_rate <= 0:
                        print("Lãi suất phải > 0!")
                        continue
                else:
                    print("Lãi suất phải là số!")
                    continue
                break

            while True:
                new_term = input("Nhập kỳ hạn mới (tháng): ").strip()
                if new_term.isdecimal():
                    new_term = int(new_term)
                    if new_term <= 0:
                        print("Kỳ hạn phải > 0!")
                        continue
                else:
                    print("Kỳ hạn phải là số nguyên!")
                    continue
                break

            found["interest_rate"] = new_rate / 100
            found["term"] = new_term
            print("Cập nhật thông tin thành công!")

        case 4:
            print("4. Tất toán hoặc xóa sổ tiết kiệm")
            acc_id = input("Nhập mã sổ cần tất toán: ").strip().upper()
            found = None
            for acc in accounts:
                if acc["id"] == acc_id:
                    found = acc
                    break
            if not found:
                print("Không tìm thấy mã sổ!")
                continue

            interest = acc["balance"] * acc["interest_rate"] * acc["term"] / 12
            total = acc["balance"] + interest
            print(f"Sổ tiết kiệm của {acc['name']} đã tất toán.")
            print(f"Tổng tiền nhận được: {total:,.0f} VND (bao gồm lãi {interest:,.0f} VND)")
            acc["status"] = "closed"

        case 5:
            print("5. Tính lãi dự kiến khi đến hạn")
            acc_id = input("Nhập mã sổ cần tính lãi: ").strip().upper()
            found = None
            for acc in accounts:
                if acc["id"] == acc_id:
                    found = acc
                    break
            if not found:
                print("Không tìm thấy mã sổ!")
                continue

            interest = acc["balance"] * acc["interest_rate"] * acc["term"] / 12
            print(f"Lãi dự kiến khi đến hạn: {interest:,.0f} VND")

        case 6:
            print("6. Kiểm tra điều kiện rút trước hạn")
            acc_id = input("Nhập mã sổ cần kiểm tra: ").strip().upper()
            found = None
            for acc in accounts:
                if acc["id"] == acc_id:
                    found = acc
                    break
            if not found:
                print("Không tìm thấy mã sổ!")
                continue

            print("Nếu rút trước hạn, chỉ được hưởng 50% lãi suất dự kiến.")
            interest = acc["balance"] * acc["interest_rate"] * acc["term"] / 12 * 0.5
            total = acc["balance"] + interest
            print(f"Tổng tiền nhận được khi rút trước hạn: {total:,.0f} VND (bao gồm lãi {interest:,.0f} VND)")

        case 7:
            print("Thoát chương trình. Tạm biệt!")
            break

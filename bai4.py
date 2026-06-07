# Phân tích thiết kế hàm
# Hàm calculate_average
# Input:
# student: dictionary chứa thông tin sinh viên
# Output:
# Trả về float là điểm trung bình
# Pseudocode:
# Lấy điểm Toán, Lý, Hóa.
# Tính (Toán + Lý + Hóa)/3
# Trả về kết quả
# Hàm display_grades
# Input:
# records: danh sách sinh viên
# Output:
# Không trả về gì, None, chỉ hiển thị
# Pseudocode:
# Kiểm tra danh sách rỗng
# Duyệt từng sinh viên
# Tính ĐTB bằng calculate_average()
# Xếp loại học lực
# In bảng điểm
# Hàm update_student_score
# Input:
# records: danh sách sinh viên
# Output:
# Không trả về gì, None
# Pseudocode:
# Nhập mã sinh viên
# Chuẩn hóa mã
# Tìm sinh viên
# Nếu không có thì báo lỗi
# Chọn môn học
# Nhập điểm mới
# Kiểm tra hợp lệ
# Cập nhật điểm
# Hàm generate_report
# Input:
# records: danh sách sinh viên
# Output:
# Không trả về gì, None
# Pseudocode:
# Kiểm tra danh sách rỗng
# Đếm số sinh viên đỗ/trượt
# Tính tỷ lệ phần trăm
# In báo cáo
# Hàm find_valedictorian
# Input:
# records: danh sách sinh viên
# Output:
# Không trả về gì, None
# Pseudocode:
# Kiểm tra danh sách rỗng
# Tìm sinh viên có ĐTB cao nhất
# In thông tin thủ khoa

student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")

def avg_score(student):
    return (student["math"] + student["physics"] + student["chemistry"])/3

def rank(avg):
    if avg >= 8:
        return "Giỏi"
    elif avg >= 6.5:
        return "Khá"
    elif avg >= 5:
        return "Trung bình"
    return "Yếu"

def show_list(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records,start=1):
        avg = avg_score(student)
        print(f"{i}. [{student['student_id']}] {student['name']} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {avg:.2f} - {rank(avg)}")

def find_id(records,student_id):
    for student in records:
        if student["student_id"] ==student_id:
            return student
    return None

def check(score_input):
    try:
        score = float(score_input)
        return 0 <= score <= 10
    except ValueError:
        return False
def edit_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    student = find_id(records, student_id)
    if student is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return
    while True:
        subject = input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): ")
        if subject in ["1","2","3"]:
            break
        print("Lựa chọn không hợp lệ!")
    while True:
        score= input("Nhập điểm mới: ")
        if check(score):
            score =float(score)
            break
        print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
    if subject =="1":
        student["math"]= score
        subject_name = "Toán"
    elif subject =="2":
        student["physics"] =score
        subject_name ="Lý"
    else:
        student["chemistry"] =score
        subject_name ="Hóa"
    print(f">> Đã cập nhật điểm {subject_name} của sinh viên '{student['name']}' thành {score}")
def report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    passed = 0
    failed = 0
    for student in records:
        avg = avg_score(student)
        if avg >= 5:
            passed += 1
        else:
            failed += 1
    total = len(records)
    pass_rate = passed / total * 100
    fail_rate = failed / total * 100
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {fail_rate:.2f}%)")

def top_student(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    best_student = records[0]
    max_avg = avg_score(records[0])
    for student in records[1:]:
        avg = avg_score(student)
        if avg > max_avg:
            max_avg = avg
            best_student = student
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {best_student['name']} (Mã: {best_student['student_id']})")
    print(f"Điểm Trung Bình: {max_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
while True:
    menu()
    choice = input("Chọn chức năng: ")
    if choice =="1":
        show_list(student_records)
    elif choice =="2":
        edit_score(student_records)
    elif choice =="3":
        report(student_records)
    elif choice =="4":
        top_student(student_records)
    elif choice =="5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
# Sửa mã xử lý giao dịch học phí
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# Phân tích ngắn (giải thích trong code):
# - transaction.strip() không thay đổi chuỗi gốc vì chuỗi là bất biến; phải gán lại hoặc dùng kết quả trả về.
# - Dấu phân隔 thực tế là '|' nên split('|') mới đúng; split('-') là sai và làm lệch parts.
# - Sau split cần .strip() từng phần để loại khoảng trắng thừa quanh mỗi trường.
# - Cần chuyển amount sang số (int) trước khi định dạng với dấu phẩy.

# Xử lý đúng:
transaction = transaction.strip()                  # loại khoảng trắng ở 2 đầu
parts = transaction.split("|")                   # tách theo '|'

# Loại khoảng trắng thừa cho từng phần
parts = [p.strip() for p in parts]

student_name = parts[0].title()                    # chuẩn hóa tên
course_code = parts[1]                             # mã khóa học giữ nguyên

amount = int(parts[2])                         # chuyển số tiền sang int

status = parts[3].upper() if len(parts) > 3 else ""

formatted_amount = f"{amount:,}"                 # định dạng có dấu phẩy

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", formatted_amount, "VND")
print("Trạng thái:", status)

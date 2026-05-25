print('---HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN---')
name_patient = input('Nhập tên bệnh nhân: ')
weight = input('Nhập cân nặng bệnh nhân: ')
weight = float(weight)
print('---KIỂM TRA DỮ LIỆU LƯU TRỮ---')
print('Bệnh nhân: ', name_patient)
print('Cân nặng: ', weight)


# input() trong Python luôn trả về kiểu str (chuỗi), dù người dùng nhập số.
# Luồng thực thi:
# In tiêu đề
# Nhập name_patient string
# Nhập weight là số
# In lại dữ liệu vẫn là string
# Vấn đề:
# weight = input lưu dữ liệu dạng chuỗi
# Khi cần tính toán hoặc kiểm tra số liệu y tế, kiểu dữ liệu sai lỗi logic
# Nguyên nhân:
# Python không tự động ép kiểu dữ liệu từ input sang số
# Người dùng nhập “65” nhưng hệ thống hiểu là "65" (string)
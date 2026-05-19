from datetime import datetime

# =========================
# NHẬP THÔNG TIN BỆNH NHÂN
# =========================

ten = input("Nhập tên bệnh nhân: ")
nam_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi_kham = float(input("Nhập chi phí khám: "))

# =========================
# KIỂM TRA DỮ LIỆU HỢP LỆ
# =========================

nam_hien_tai = datetime.now().year

if ten.strip() == "":
    print("Lỗi: Tên không được để trống")
    exit()

if nam_sinh < 1900 or nam_sinh > nam_hien_tai:
    print("Lỗi: Năm sinh không hợp lệ")
    exit()

if so_ngay_benh < 0:
    print("Lỗi: Số ngày bị bệnh phải >= 0")
    exit()

if nhiet_do < 30 or nhiet_do > 45:
    print("Lỗi: Nhiệt độ không hợp lệ")
    exit()

if chi_phi_kham <= 0:
    print("Lỗi: Chi phí khám phải > 0")
    exit()

# =========================
# TÍNH TOÁN THÔNG TIN
# =========================

tuoi = nam_hien_tai - nam_sinh

phu_phi = chi_phi_kham * 0.1

tong_chi_phi = chi_phi_kham + phu_phi

# =========================
# PHÂN LOẠI TÌNH TRẠNG
# =========================

if nhiet_do > 38 and so_ngay_benh > 3:
    tinh_trang = "Nguy hiểm"
elif nhiet_do > 38:
    tinh_trang = "Sốt cao"
elif nhiet_do > 37.5:
    tinh_trang = "Sốt nhẹ"
else:
    tinh_trang = "Bình thường"

# =========================
# ĐÁNH GIÁ MỨC ĐỘ ƯU TIÊN
# =========================

if tinh_trang == "Nguy hiểm":
    if tuoi > 60:
        uu_tien = "Cấp cứu"
    else:
        uu_tien = "Ưu tiên cao"
else:
    uu_tien = "Bình thường"

# =========================
# ĐÁNH GIÁ MỨC CHI PHÍ
# =========================

muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

# =========================
# HIỂN THỊ KẾT QUẢ
# =========================

print("\n===== THÔNG TIN BỆNH NHÂN =====")
print("Tên bệnh nhân:", ten)
print("Tuổi:", tuoi)
print("Số ngày bị bệnh:", so_ngay_benh)
print("Nhiệt độ:", nhiet_do, "°C")
print("Chi phí khám:", chi_phi_kham)
print("Phụ phí:", phu_phi)
print("Tổng chi phí:", tong_chi_phi)
print("Tình trạng sức khỏe:", tinh_trang)
print("Mức độ ưu tiên:", uu_tien)
print("Mức chi phí:", muc_chi_phi)
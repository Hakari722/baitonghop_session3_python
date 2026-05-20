tiep_tuc = "y"

while tiep_tuc == "y":
    so_luong = int(input("Nhập số lượng nhân viên: "))
    dem = 1
    while dem <= so_luong:
        print("\nNhân viên", dem)
        ten = input("Tên nhân viên: ")
        so_ngay = int(input("Số ngày đi làm: "))
        print("Thông tin nhân viên:")
        print("Tên:", ten)
        print("Số ngày đi làm:", so_ngay)
        if so_ngay >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")
        dem += 1
    tiep_tuc = input("\nTiếp tục chương trình? (y/n): ")

print("Chương trình kết thúc")
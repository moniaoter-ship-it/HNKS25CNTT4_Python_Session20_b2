# Tính thưởng RP cho tuyển thủ và xử lý lỗi dữ liệu.

data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

# Tính thưởng RP cho tuyển thủ và xử lý lỗi dữ liệu.
def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for p in ds:
        t = p[0]

        try:
            m = p[1]
            r = p[2]

            b = (m * 10) + (int(r) * 0.5)
            print("Tuyển thủ", t, "nhận được", b, "RP")

        except IndexError:
            print("Tuyển thủ", t, ": Lỗi - Hồ sơ bị thiếu thông tin!")

        except ValueError:
            print("Tuyển thủ", t, ": Lỗi - Dữ liệu MMR không hợp lệ!")

    print("--- HOÀN TẤT ---")

process(data)
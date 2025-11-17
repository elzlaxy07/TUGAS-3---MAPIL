nilai_a = float(input("Masukkan nilai ujian A: "))
nilai_b = float(input("Masukkan nilai ujian B: "))
rata_rata = (nilai_a + nilai_b)/2

print("Nilai A = ", nilai_a)
print("Nilai B = ", nilai_b)
print("Rata-Rata = ", rata_rata)
if rata_rata >= 78:
    print("Selamat! Anda Lulus")
else:
    print("Mohon Maaf! Anda Tidak Lulus")
#nama :rifat satria kautsar
#nim:22615069
# Program Menghitung Nilai Akhir Mahasiswa

# Data masukan (Data Uji A)
data_a = [
    ("Ayu", 80, 90),
    ("Budi", 75, 85),
    ("Citra", 90, 88)
]

# Data masukan (Data Uji B)
data_b = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]


# Menampilkan Data Uji A
print("========== DATA UJI A ==========")

total = 0

# Header tabel dengan kolom sejajar
print(f"{'Nama':<12} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
print("-" * 44)

# Memproses data dan menghitung total nilai akhir
for nama, tugas, kuis in data_a:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<12} {tugas:>8.2f} {kuis:>8.2f} {akhir:>12.2f}")

# Menghitung rata-rata nilai akhir kelas
rata = total / len(data_a)

print("-" * 44)
print(f"{'Rata-rata Nilai Akhir Kelas':<30} {rata:>12.2f}")


# Menampilkan Data Uji B
print("\n========== DATA UJI B ==========")

total = 0

# Header tabel dengan kolom sejajar
print(f"{'Nama':<12} {'Tugas':>8} {'Kuis':>8} {'Nilai Akhir':>12}")
print("-" * 44)

# Memproses data dan menghitung total nilai akhir
for nama, tugas, kuis in data_b:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir
    print(f"{nama:<12} {tugas:>8.2f} {kuis:>8.2f} {akhir:>12.2f}")

# Menghitung rata-rata nilai akhir kelas
rata = total / len(data_b)

print("-" * 44)
print(f"{'Rata-rata Nilai Akhir Kelas':<30} {rata:>12.2f}")

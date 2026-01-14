print("=== Program Hitung Rata-Rata (Manual) ===")

try:
    bil1 = float(input("Masukkan bilangan 1: "))
    bil2 = float(input("Masukkan bilangan 2: "))
    bil3 = float(input("Masukkan bilangan 3: "))
    bil4 = float(input("Masukkan bilangan 4: "))
    bil5 = float(input("Masukkan bilangan 5: "))

    total = bil1 + bil2 + bil3 + bil4 + bil5

    rata_rata = total / 5

    print("\n------------------------------")
    print(f"Total jumlah: {total}")
    print(f"Rata-rata: {rata_rata}")

except ValueError:
    print("\n⚠️ Terjadi Kesalahan: Pastikan semua input adalah ANGKA, bukan huruf.")
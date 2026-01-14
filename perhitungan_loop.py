print("=== Program Hitung Rata-Rata (Dengan Validasi) ===")

list_bilangan = []

for i in range(5):
    while True:
        try:
            bilangan = float(input(f"Masukkan bilangan ke-{i+1}: "))
            
            list_bilangan.append(bilangan)
            break 
            
        except ValueError:
            print("⚠️ Error: Masukan harus berupa angka! Silakan coba lagi.\n")

total = sum(list_bilangan)
rata_rata = total / 5

print("\n------------------------------")
print(f"Bilangan yang dimasukkan: {list_bilangan}")
print(f"Total jumlah: {total}")
print(f"Rata-rata: {rata_rata}")
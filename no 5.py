angka = int(input("masukkan angka: "))

rows = []

for i in range(1, angka + 1, 1):
    rows.append(i)
    loop = "".join(map(str, rows))
    print(loop)
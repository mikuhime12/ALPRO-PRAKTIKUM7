n = int(input("masukkan bilangan(n): "))

# inisialisasi variabel
total = 0
i = 1

# menggunakan perulangan while untuk menjumlahkan bilangan dari 1 hingga n

while i <= n :
    total+=i     #menambahkan nilai i ke total
    i+=1   #menambahkan 1 ke i
    
# menghitung rata rata
rata_rata = total/n

print(f"rata rata bilangan {n} adalah: {rata_rata}")
    


nilai_mahasiswa = [80, 90, 70, 65, 75]

# inisialisasi variabel
lulus = 0
tidak_lulus = 0
i = 0

# menggunakan perulangan while
while i < len(nilai_mahasiswa):
    if nilai_mahasiswa[i] > 75 :
        lulus += 1
        
    else :
        tidak_lulus += 1
    i += 1 #increment untuk iterasi berikutnya
    
print("jumlah mahasiswa yang lulus:", lulus)
print("jumlah mahasiswa yang tidak lulus:", tidak_lulus)




angka = int(input("masukkan angka: "))

if angka > 1 :
    
    
    for i in range(2, int(angka ** 0.5) + 1  ) :
        if angka % i == 0 :
            print(f"{angka} bukan bilangan prima")
            print(f"karena {angka} habis dibagi {i}.")
            break
        
    else :
            print(f"{angka} adalah bilangan prima.")
            
            
else :
    print(f"{angka} bukan bilangan prima karena kurang dari atau sama dengan 1.")
    




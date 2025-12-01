




print("\n1. VARIABEL DAN TIPE DATA")
print("-" * 50)


umur = 17  
tinggi = 165.5  
nama = "Budi Santoso"  
hobi = ["membaca", "bermain game", "coding"]  


print(f"Variabel umur = {umur}, tipe: {type(umur)}")
print(f"Variabel tinggi = {tinggi}, tipe: {type(tinggi)}")
print(f"Variabel nama = {nama}, tipe: {type(nama)}")
print(f"Variabel hobi = {hobi}, tipe: {type(hobi)}")




print("\n2. LIST DAN MANIPULASI")
print("-" * 50)


belanja = ["beras", "minyak", "telur"]
print(f"Daftar belanja awal: {belanja}")


belanja.append("gula")
belanja.append("kopi")
print(f"Daftar belanja setelah ditambah: {belanja}")


print("\nDaftar Belanja:")
for i, item in enumerate(belanja, 1):
    print(f"{i}. {item}")




print("\n3. DICTIONARY")
print("-" * 50)


harga = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

print("Daftar Harga Belanjaan:")
for item, hrg in harga.items():
    print(f"{item.capitalize()}: Rp {hrg:,}")


total = sum(harga.values())
print(f"\nTotal Harga Belanjaan: Rp {total:,}")




print("\n4. FUNGSI")
print("-" * 50)

def hitung_persegi_panjang(panjang, lebar):
    """
    Fungsi untuk menghitung luas dan keliling persegi panjang
    
    Parameter:
    panjang (float): panjang persegi panjang
    lebar (float): lebar persegi panjang
    
    Return:
    tuple: (luas, keliling)
    """
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling


p = 10
l = 5
luas, keliling = hitung_persegi_panjang(p, l)

print(f"Persegi panjang dengan panjang {p} cm dan lebar {l} cm")
print(f"Luas: {luas} cm²")
print(f"Keliling: {keliling} cm")




print("\n5. PERCABANGAN")
print("-" * 50)


try:
    usia = int(input("Masukkan usia Anda: "))
    
    
    if 0 <= usia <= 13:
        kategori = "Anak"
    elif 14 <= usia <= 24:
        kategori = "Remaja"
    elif 25 <= usia <= 49:
        kategori = "Dewasa"
    elif usia >= 50:
        kategori = "Lansia"
    else:
        kategori = "Usia tidak valid"
    
    print(f"Kategori usia: {kategori}")
    
except ValueError:
    print("Error: Masukkan angka yang valid!")

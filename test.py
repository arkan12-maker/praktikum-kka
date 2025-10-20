# Casting tipe data
angka_str = "456"
angka_str_ke_int = int(angka_str)
print("Sebelum casting :", angka_str, ", tipe datanya adalah", type(angka_str))
print("Setelah casting :", angka_str_ke_int, ", tipe datanya adalah", type(angka_str_ke_int))
print("……………………………………………..")

angka_int = 12345
angka_int_ke_str = str(angka_int)
print("Sebelum casting :", angka_int, ", tipe datanya adalah", type(angka_int))
print("Setelah casting :", angka_int_ke_str, ", tipe datanya adalah", type(angka_int_ke_str))
print("……………………………………………..")

angka_bulat = 1
angka_bulat_ke_bool = bool(angka_bulat)
print(angka_bulat_ke_bool, type(angka_bulat_ke_bool))
angka_bulat = 0
angka_bulat_ke_bool = bool(angka_bulat)
print(angka_bulat_ke_bool, type(angka_bulat_ke_bool))
print("……………………………………………..")

# Operator perbandingan
8 == 8
8 != 9
8 > 9
8 < 9
8 <= 9
9 >= 9
print("……………………………………………..")

# Operator logika
benar = True
benar_juga = True
print(benar and benar_juga)
print(benar or benar_juga)
print(not benar_juga)
5 > 6 and 6 < 7
print("……………………………………………..")

# Operator aritmatika
angka1 = 8
angka2 = 2
jumlah = angka1 + angka2
print(f"Hasil penjumlahan {angka1} dengan {angka2} adalah : {jumlah}\n")
selisih = angka1 - angka2
print(f"Hasil pengurangan {angka1} dengan {angka2} adalah : {selisih}\n")
perkalian = angka1 * angka2
print(f"Hasil perkalian {angka1} dengan {angka2} adalah : {perkalian}\n")
pembagian = angka1 / angka2
print(f"Hasil pembagian {angka1} dengan {angka2} adalah : {pembagian}\n")
sisa_bagi = angka1 % angka2
print(f"Sisa bagi {angka1} dengan {angka2} adalah : {sisa_bagi}\n")
pangkat = angka1 ** angka2
print(f"Hasil pangkat {angka1} pangkat {angka2} adalah : {pangkat}\n")
print("……………………………………………..")

# Input Output
nama = str(input("Siapa namamu : "))
umur = int(input("Berapa umurmu : "))
print("Nama: ", nama)
print("Umur: ", umur)
print("……………………………………………..")

print('Halo semuanya! Saya', nama, 'berumur', umur, 'tahun')
print(f'Halo semuanya! Saya {nama} berumur {umur} tahun')
print('Halo semuanya! Saya %s berumur %d tahun' % (nama, umur))
print(30 * "=")
print("Program Kalkulator Suhu")
print(30 * "=")
print("……………………………………………..")

# Kondisi dan Exception Handling
try:
    ipk = float(input("Masukkan IPK kamu: "))
    if 4.0 >= ipk >= 0.0:
        if 4.0 >= ipk >= 3.80:
            print(f"Keren! Kamu dapat predikat magna cumlaude dengan IPK {ipk}")
        elif 3.50 <= ipk < 3.80:
            print(f"Hebat!! Kamu dapat predikat cumlaude dengan IPK {ipk}")
        elif 3.00 <= ipk < 3.50:
            print(f"IPK kamu cukup stabil")
        elif ipk < 3.0:
            print(f"Kamu perlu meningkatkan IPK kamu")
    else:
        print(f"Maaf, IPK {ipk} tidak valid")
except:
    print("Masukkan IPK yang valid")
print("……………………………………………..")

try:
    kode_status = int(input("Masukkan kode status: "))
    print("Kode kamu berarti")
    match kode_status:
        case 200:
            print("Berhasil!")
        case 400:
            print("Permintaan Buruk")
        case 401:
            print("Tidak Terotorisasi")
        case 402:
            print("Pembayaran Diperlukan")
        case 403:
            print("Dilarang")
        case 404:
            print("Tidak Ditemukan")
        case 500:
            print("Kesalahan Server Internal")
except:
    print("Masukkan kode status yang valid")
print("……………………………………………..")

angka = 3
hasil = "Bilangan Genap" if angka % 2 == 0 else "Bilangan Ganjil"
print(hasil)
print("……………………………………………..")

for i in range(5):
    print(i)
print("……………………………………………..")

for i in range(5):
    print("Data science itu mudah!")
print(50 * "=")
for i in range(1, 5, 2):
    print("Data science itu mudah!")
print("……………………………………………..")

kalimat = "Saya ingin menguasai data science"
for huruf in kalimat:
    print(huruf)
print("……………………………………………..")

for indeks, huruf in enumerate(kalimat):
    print(f"Indeks {indeks}. {huruf}")
print("……………………………………………..")

for i in range(5, 1, -1):
    print("Saya ingin data besar")
print("……………………………………………..")

for i in range(5):
    if i == 2:
        continue
    if i == 4:
        break
    print(i)
print("……………………………………………..")

hitung = 0
while hitung < 4:
    print("Tetap semangat magang!")
    hitung += 1
print("……………………………………………..")

print("~ Terimakasih ~")

print ("       PROGRAM PENGHITUNG SISA UANG IBU      ") # Nampilin judul program
print ("======================================") # Garis biar rapi

# Input (nyiapin data awal)
uang_ibu = 200000   # Uang ibu dari awal ada Rp 200.000
harga_telorperkg = (int(input("Masukan Harga Telur Perkilo :"))) # Minta input harga telur per kg dari user
berat_telur = (int(input("Berapa Berat Telur Yang Dibeli?")))   # Minta input berapa kilo telur dibeli
harga_angkot = (int(input("Masukan Harga Angkot Sekali Jalan :"))) # Minta input ongkos angkot sekali jalan
harga_pp = (input("Apakah Untuk Pulang Dan Pergi? (y/n) :")).lower() # Minta input apakah naik angkot pp (y/n), terus diubah jadi huruf kecil biar aman

# Kondisi kalau jawabannya "y" (ya, berarti pulang pergi)
if harga_pp == "y":
    total_telor = harga_telorperkg * berat_telur   # Total harga telur = harga per kilo * jumlah kilo
    total_ongkos = harga_angkot * 2                # Ongkos jadi 2x karena pulang pergi
    total_pengeluaran = total_telor + total_ongkos # Hitung total semua pengeluaran
    sisa_uang = uang_ibu - total_pengeluaran       # Uang sisa = uang awal - total pengeluaran    

    # Output (hasil perhitungan kalau pulang pergi)
    print ("======================================")
    print ("Total Pengeluaran Ibu Beli Telor : Rp.", total_telor)
    print ("Total Pengeluaran Ongkos Pulang Pergi Ibu : Rp.", total_ongkos)
    print ("Total Pengeluaran Keseluruhan Uang Ibu : Rp.", total_pengeluaran)
    print ("Sisa Uang Ibu Sekarang : Rp.", sisa_uang)
    print ("======================================")

# Kalau jawabannya "n" (tidak, berarti cuma sekali jalan)
else:
    total_telor = harga_telorperkg * berat_telur   # Sama aja, hitung total harga telur
    total_ongkos = harga_angkot                    # Ongkos cuma sekali jalan
    total_pengeluaran = total_telor + total_ongkos # Hitung semua pengeluaran
    sisa_uang = uang_ibu - total_pengeluaran       # Sisa uang dihitung lagi

    # Output (hasil perhitungan kalau sekali jalan)
    print ("======================================")
    print ("Total Pengeluaran Ibu Beli Telor : Rp.", total_telor)
    print ("Total Pengeluaran Ongkos Pulang Pergi Ibu : Rp.", total_ongkos)
    print ("Total Pengeluaran Keseluruhan Uang Ibu : Rp.", total_pengeluaran)
    print ("Sisa Uang Ibu Sekarang : Rp.", sisa_uang)
    print ("======================================")

#Data Toko
import datetime
waktu_sekarang= datetime.datetime.now()
nama_toko= "Mega Cerme Mart"
alamat_toko= "Jl. Raya Cerme Lor 176,Cerme"
no_telpon= "0812-8686-3600"
kasir="Budi"

#Daftar Belanja
belanjaan=[]
total_belanja = 0

#Input Belanjaan Kasir
print(f"--- SELAMAT DATANG DI {nama_toko.upper()} ---")
while True:
    nama_barang = input("Nama Barang : ")
    jumlah = int(input("Jumlah (Qty) : "))
    harga = int(input("Harga Satuan : "))
    sub_total=jumlah*harga
    belanjaan.append([nama_barang, jumlah, harga, sub_total])
    total_belanja += sub_total
    #Belanjaan lebih dari satu
    lanjut = input("Tambah barang lagi? (y/t): ")
    if lanjut.lower() == 't':
        break

#Pembayaran
ppn=0.12
total_pajak=total_belanja*(1+ppn)
print("\n" + "-"*40)
print(f"Total Tagihan: Rp {total_pajak:,}".replace(',', '.')) 

#diskon dan pajak
while True:
    disk=int(input("Masukkan diskon yang didapat(1-100): "))
    if disk >100 :
        print("Mohon massukkan diskon (1-100)")
    else:
        diskon1=disk/100
        diskon=total_pajak*diskon1
        break


grand_total=total_pajak-diskon

grand_total=round(grand_total)
print(f"Grand Total:{grand_total}")
while True:
    bayar = int(input("Uang Tunai   : Rp "))
    if bayar >= grand_total:
        kembali = bayar - grand_total
        break
    else:
        print("Uang tidak cukup, silakan input ulang.")

#Struk belanja
print("\n\n")
print("="*40)
print(nama_toko.center(40))
print(alamat_toko.center(40))
print(f"Telp: {no_telpon}".center(40))
print("-" * 40)
print(f"Tanggal: {waktu_sekarang.strftime('%Y-%m-%d   %H:%M:%S')}")
print(f"Kasir  : {kasir}")
print("-" * 40)

no = 1
for item in belanjaan:
    print(f"{no}. {item[0]}")
    print(f"   {item[1]} x {item[2]:,} = Rp {item[3]:,}".replace(',', '.'))
    no += 1

print("-" * 40)
print(f"Total Item  : {len(belanjaan)}")
print(f"Sub Total   : Rp {total_belanja:,}".replace(',', '.'))
print(f"Total       : Rp {grand_total:,}".replace(',', '.'))
print(f"Diskon      : {disk}%")
print("PPN         : 12%")

print(f"Bayar (Cash): Rp {bayar:,}".replace(',', '.'))
print(f"Kembali     : Rp {kembali:,}".replace(',', '.'))
print("="*40)
print("Terimakasih Telah Berbelanja".center(40))
print("="*40)
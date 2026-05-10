# PROGRAM CHECKSUM DATA PROFIL USER MENGGUNAKAN MD5
# NIA RAHMADANI / 105841103724 / 4B

import hashlib

# FUNGSI BUAT HASH MD5
def buatMD5(data):
    return hashlib.md5(data.encode()).hexdigest()

# INPUT DATA AWAL USER
namaLama = input("Masukkan Nama Awal : ")
emailLama = input("Masukkan Email Awal : ")
hpLama = input("Masukkan No HP Awal : ")

# GABUNGKAN DATA AWAL
dataLama = namaLama + emailLama + hpLama

# HASH MD5 DATA AWAL
hashLama = buatMD5(dataLama)

print("\nDATA AWAL USER")
print("Nama  :", namaLama)
print("Email :", emailLama)
print("No HP :", hpLama)
print("Hash MD5 Lama :", hashLama)

print("\n")

# INPUT DATA BARU USER
namaBaru = input("Masukkan Nama Baru : ")
emailBaru = input("Masukkan Email Baru : ")
hpBaru = input("Masukkan No HP Baru : ")

# GABUNGKAN DATA BARU
dataBaru = namaBaru + emailBaru + hpBaru

# HASH MD5 DATA BARU
hashBaru = buatMD5(dataBaru)

print("\nDATA BARU USER")
print("Nama  :", namaBaru)
print("Email :", emailBaru)
print("No HP :", hpBaru)
print("Hash MD5 Baru :", hashBaru)

print("\nPERBANDINGAN HASH")
print("Hash Lama :", hashLama)
print("Hash Baru :", hashBaru)

# PERBANDINGAN HASH
if hashLama == hashBaru:
    print("\nHASIL : Data tidak berubah")
else:
    print("\nHASIL : Data telah berubah / dimodifikasi")
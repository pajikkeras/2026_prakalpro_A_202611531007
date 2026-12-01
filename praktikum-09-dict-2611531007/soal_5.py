n = input()
setor = {}
for i in range(n):
    data = input().split()
    nama = data[0]
    nominal = int(data[1])

    if nama in setor:
        setor 

# 1. Baca n, lalu baca n baris dengan perulangan
n = int(input())
setoran = {}

for _ in range(n):
    data = input().split()
    nama = data[0]
    nominal = int(data[1])
    
    # 2. Simpan total setoran tiap nama di sebuah dictionary
    if nama in setoran:
        setoran[nama] += nominal
    else:
        setoran[nama] = nominal

# 3. Cetak rekap tiap mahasiswa, total kas, dan penyetor terbesar
total_kas = 0
top_nama = ""
top_nominal = -1

for nama, total in setoran.items():
    print(f"{nama}: {total}")
    total_kas += total
    
    # Gunakan '>' (bukan '>=') agar jika ada nilai sama, yang muncul lebih dulu tetap terpilih
    if total > top_nominal:
        top_nominal = total
        top_nama = nama

print(f"Total cash: {total_kas}")
print(f"Top contributor: {top_nama} ({top_nominal})")
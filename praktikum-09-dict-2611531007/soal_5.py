n = int(input())
kas = {}

for i in range(n):
    data = input().split()
    nama = data[0]
    nominal = int(data[1])

    if nama in kas:
        kas[nama] += nominal
    else:
        kas[nama] = nominal

totalkas = 0
topnama = ""
topjumlah = -1

for nama, total in kas.items():
    print(f"{nama}: {total}")
    totalkas += total

    if total > topjumlah:
        topjumlah = total
        topnama = nama

print(f"Total cash: {totalkas}")
print(f"Top contributor: {topnama} ({topjumlah})")
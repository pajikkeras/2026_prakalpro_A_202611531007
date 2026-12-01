b1 = input("Submitted: ").split()
b2 = input("Not Submitted: ").split()

setb1 = set(b1)
setb2 = set(b2)
jumlah_ngumpul = len(setb2)
irisan = setb1 - setb2

print(f"Submitted:  {jumlah_ngumpul} students")
print(f"Not SUbmitted: {len(irisan)} students")

for no in b1:
    if no not in b2:
        print(no)
#Format string

#contoh generic
nama = "faisal"
cformat = f"nama : {nama}"
print(cformat)

#angka
angka = 2005
cformat = f"angka = {angka}"
print(cformat)

#boolean
boolean = True
cformat = f"boolean = {boolean}"
print(cformat)

angka = 15 
cformat = f"bilangan bulat : {angka:d}"
print(cformat)

#bilangan ribuan
angka = 20000
cformat = f"ribuan = {angka:,}"
print(cformat)

#bilangan decimal
angka = 265.89090
cformat = f"decimal ={angka:.2f}"
print(cformat)
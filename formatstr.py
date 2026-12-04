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
angka = 265.89690
cformat = f"decimal ={angka:.2f}"
print(cformat)

cformat = f"desimal = {angka:09.3f}"
print(cformat)

#menampilkan plus minus 

angka_minus = -9
angka_plus = 1888.90
format_minus = f"minus = {angka_minus:+}"
format_plus = f"plus = {angka_plus:+.2f}"
print(format_minus)
print(format_plus)
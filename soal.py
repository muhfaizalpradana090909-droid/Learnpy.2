#file latihan

##A. penggabungan string
## A.1
depan = ("budi")
belakang = ("santoso")
print(depan + " " + belakang)

##A.2 apa output dari "python" + 3
python = ("python" + '3')
print(python) #hasilnya akan error karena 3 merupakan type data interger bukan string dan tidak bisa di gabungkan

##B. menghitung panjang string
#B.3 
world = len("hallo world")
print(world)

#B.4

spasi1 = len("")
print(spasi1)
spasi2 = len("  ")
print(spasi2)


##C. mengecek karakter dalam string
#C.5
cek = ("on" in "python")
print(cek)
class hero :
    def __init__(self, simbol,baris,kolom):
        self.simbol = simbol
        self.baris = baris
        self.kolom = kolom

    def pindah (self,baris2,kolom2,peta) :
        if 0 <= baris2 < peta.baris and 0 <=kolom2 < peta.kolom :
            self.baris = baris2
            self.kolom = kolom2
        else :
            print ("posisi ada diluar map")

class peta :
    def __init__(self,baris,kolom):
        self.baris=baris
        self.kolom=kolom

    def display(self,hero) :
        for i in range (self.baris) :
            for j in range (self.kolom) :
                if i == hero.baris and j == hero.kolom :
                    print(hero.simbol, end=" ")
                else :
                    print ("-", end= " ")
            print ()
        print()

print ("############ LUAS MAP ############")
baris_peta = int(input("masukkan total baris: "))
kolom_peta= int(input("masukkan total kolom: "))
print ()
Peta = peta (baris_peta, kolom_peta)

print ("############ Hero ############")
simbol = input("masukkan simbol hero : ")
print ()

while True :
    print ("############ POSISI HERO ############")
    baris = int(input("masukkan baris : "))
    kolom = int(input("masukkan kolom : "))

    if 0 <= baris < baris_peta and 0 <= kolom < kolom_peta:
        break
    else:
                print("Posisi tidak valid")

karakter = hero(simbol,baris,kolom)
Peta.display(karakter)

while True :
    print ("masukkan tujuan (-1 untuk keluar) :")
    baris2 = int(input("baris : "))
    if baris2 == -1 :
        break 

    kolom2 = int(input("kolom : "))

    karakter.pindah (baris2,kolom2,Peta)
    Peta.display(karakter)



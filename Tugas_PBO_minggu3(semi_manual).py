class hero :
    def __init__(self, simbol,baris,kolom):
        self.simbol = simbol
        self.baris = baris
        self.kolom = kolom

    def gerak(self,baris2,kolom2,peta):
        if 0 <= baris2 < peta.baris and 0 <=kolom2 < peta.kolom :
            self.baris = baris2
            self.kolom = kolom2
        else :
            print ("posisi ada diluar map")

class peta :
    def __init__(self,baris,kolom):
        self.baris=baris
        self.kolom=kolom
        self.papan= []
        
        for i in range (baris) :
            maps= []
            for j in range (kolom):
                maps.append("-")
            self.papan.append(maps)

    def lokasi(self, tempat) :
        self.papan[tempat.baris][tempat.kolom] = tempat.simbol

    def display(self, hero):
        for i in range(self.baris):
            row = []
            for j in range(self.kolom):
                if i == hero.baris and j == hero.kolom:
                    row.append(hero.simbol)
                else:
                    row.append("-")
            print(" ".join(row))

char = peta (10,10)
tempat = hero ("x",1,1)

char.display(tempat)

while True :
    print ("masukkan tujuan (-1 untuk keluar) :")
    baris2 = int (input("masukkan baris :"))
    if baris2 == -1 :
        break;

    kolom2 = int(input("kolom: "))

    tempat.gerak (baris2,kolom2,char)
    char.display(tempat)
    print()

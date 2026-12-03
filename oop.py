class Vozidlo:
    def __init__(self,znacka,farba,typ_paliva,palivo = 50):
        self.znacka = znacka
        self.farba = farba
        self.typ_paliva = typ_paliva
        self.palivo = palivo
    def jazdi(self, km = 10):
        spotreba = km * 0.1
        if self.palivo >= spotreba:
            self.palivo -= spotreba
            print(f"{self.znacka} {self.farba} preslo {km} km. este ostava {self.palivo:.1f} litrov paliva")
        else:
            print(f"{self.znacka} nema dost paliva na {km} km")
    def natankuj(self,mnozstvo = 20):
        self.palivo += mnozstvo
        print(f"{self.znacka} {self.farba} natankovala {mnozstvo} litrov. v nadrzi teraz je {self.palivo:.1f} litrov {self.typ_paliva}")


class Auto(Vozidlo):
    def __init__(self, znacka, farba, typ_paliva, palivo = 50, pocet_dveri = 5):
        super().__init__(znacka, farba, typ_paliva, palivo)
        self.pocet_dveri = pocet_dveri
    def kufor(self):
        print(f"{self.znacka} {self.farba} otvorilo kufor a ma {self.pocet_dveri} dveri")
class Dodavka(Vozidlo):
    def __init__(self,znacka,farba,typ_paliva,palivo = 50,nosnost = 2000):
        super().__init__(znacka,farba,typ_paliva,palivo)
        self.nosnost = nosnost  
    def naloz(self, kg):
        if kg <= self.nosnost:
            self.nosnost -= kg
            print(f"do dodavky {self.znacka} si nalozil {kg} kg. este sa tam zmesti {self.nosnost} kg nakldu")
        else:
            print(f"do dodavky {self.zancka} chces nalozit {kg} kg . ale zmesti sa tam len {self.nosnost} kg , takze nemozes to nalozit mas smolu")
class Tesla(Auto):
    def __init__(self, znacka, farba, palivo = 80,pocet_dveri = 5):
        super().__init__(znacka, farba, "elektrina", palivo,pocet_dveri)
class Benzinak(Auto):
    def __init__(self, znacka, farba, palivo = 70,pocet_dveri = 5):
        super().__init__(znacka,farba,"benzin",palivo, pocet_dveri)
class Dieselak(Auto):
    def __init__(self, znacka, farba, palivo = 100, pocet_dveri = 5):
        super().__init__(znacka, farba, "diesel",palivo,pocet_dveri)

mojeauto = Dieselak("ferari", "cervena", 67, 2)
mojeauto.jazdi(50)
mojeauto.natankuj(15)
mojeauto.kufor()

dodavka1 = Dodavka("Iveco", "biela", "nafta")
dodavka1.naloz(800)
dodavka1.naloz(1500)
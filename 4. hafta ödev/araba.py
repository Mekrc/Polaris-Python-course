class Araba:
    def __init__(self, marka, model, yil):
        self.marka = marka
        self.model = model
        self.yil = yil

    def bilgi_ver(self):
        print(self.marka, self.model, self.yil)


araba1 = Araba("BMW", "M3", 2023)
araba2 = Araba("Mercedes", "C200", 2024)

araba1.bilgi_ver()
araba2.bilgi_ver()
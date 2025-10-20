class PersegiPanjang:
    def __init__(self, Panjang, Lebar):
        self.panjang = Panjang
        self.lebar = Lebar

    def Keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def Luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar}cm"
    
try: 
    panjang_input = int(input("Masukkan Panjang (cm): "))
    lebar_input = int(input("Masukkan Lebar (cm): "))
    
    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.Keliling(), "cm")
    print("Luas:", pp.Luas(), "cm²")

except ValueError:
    print("input harus berupa angka")


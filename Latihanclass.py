class Orang:
    def __init__(self,Nama,Umur,Alamat,Kampus):
        self.Nama = Nama
        self.Umur = Umur
        self.Alamat = Alamat
        self.Kampus = Kampus

    def print(self):
        print(f"Oooo,Namamu {self.Nama}")
        print(f"Kamu Umur {self.Umur} yaaa")
        print(f"Owalah Rumahmu di {self.Alamat} toh")
        print(f"Wihhh diKampus {self.Kampus} yaa")

def main():
    Nama = input("Siapa namamu?")
    Umur = int(input("Kamu umur berapa?")) 
    Alamat = input("Rumahmu di mana?")
    Kampus = input("Univ Mana?")
    hiha = Orang(Nama,Umur,Alamat,Kampus)
    hiha.print()

if __name__ == "__main__":
    main()
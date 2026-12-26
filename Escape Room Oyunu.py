import time
import random

def durum_goster(can, baslangic, sure):
    kalan = sure - int(time.time() - baslangic)
    print(f"\n❤️ Can: {can} | ⏱️ Kalan Süre: {kalan} sn")
    return kalan


def kacakci_karsilasmasi(can):
    print("\n👤 AYAK SESLERİ DUYDUN...")
    olay = random.choice(["izliyor", "saldiri", "kayboldu"])

    if olay == "izliyor":
        print("Bir gölge seni izliyor... ama saldırmıyor.")
    elif olay == "saldiri":
        print("KAÇIRAN KİŞİ SALDIRDI!")
        can -= 1
        print("💀 CAN KAYBETTİN!")
    else:
        print("Sesler kesildi... ama hâlâ burda olabilir.")

    return can


def oda1(envanter, can):
    print("\n--- KARANLIK ODA ---")
    print("Duvarlarda tırnak izleri var.")
    print("1) Masaya bak")
    print("2) Kapıyı zorla")

    secim = input("Seçim: ")

    if secim == "1":
        if "kağıt" not in envanter:
            print("Burada bir kağıt var... Üzerinde: 431")
            envanter.append("kağıt")
        else:
            print("Masada başka bir şey yok.")
    elif secim == "2":
        print("Kapıyı zorladın... biri bağırdı!")
        can -= 1
        print("💀 CAN KAYBETTİN!")
    else:
        print("Karanlık yanlış kararını cezalandırdı.")
        can -= 1

    # %30 ihtimalle kaçıran kişi ortaya çıkar
    if random.randint(1, 100) <= 30:
        can = kacakci_karsilasmasi(can)

    return can


def kasa(envanter, can):
    print("\n--- PASLI KASA ---")
    sifre = input("Şifreyi gir: ")

    if sifre == "431":
        print("Kasa açıldı... İçinden bir anahtar aldın.")
        if "anahtar" not in envanter:
            envanter.append("anahtar")
    else:
        print("Yanlış şifre! Arkandan nefes sesi geldi...")
        can -= 1
        print("💀 CAN KAYBETTİN!")

    return can


def oda2(can):
    print("\n--- SON ODA ---")
    print("Kaçıran kişi arkanda...")
    print("1) Saklan")
    print("2) Kapıdan koş")

    secim = input("Seçim: ")

    if secim == "1":
        print("Nefesini tuttun...")
        if random.choice([True, False]):
            print("Seni fark etmedi!")
            return can, True
        else:
            print("SENİ BULDU!")
            return can - 2, False

    elif secim == "2":
        print("Koşuyorsun!")
        if random.randint(1, 100) <= 60:
            print("Kapıyı açtın ve kaçtın!")
            return can, True
        else:
            print("Yakaladı!")
            return can - 2, False
    else:
        print("Tereddüt ettin...")
        return can - 1, False


def oyun_baslat():
    can = 3
    sure = 60
    baslangic = time.time()
    envanter = []

    print("👁️ ESCAPE ROOM – THE CAPTOR 👁️")
    print("Bir ses: 'Seni bulacağım...'")

    while "anahtar" not in envanter and can > 0:
        kalan = durum_goster(can, baslangic, sure)
        if kalan <= 0:
            print("\n⏰ ZAMAN BİTTİ. O GELDİ.")
            return

        can = oda1(envanter, can)

        if "kağıt" in envanter and "anahtar" not in envanter:
            print("\nKasayı görüyorsun.")
            print("1) Kasayı aç")
            print("2) Geri çekil")

            secim = input("Seçim: ")
            if secim == "1":
                can = kasa(envanter, can)

    if can <= 0:
        print("\n💀 YAKALANDIN. OYUN BİTTİ.")
        return

    print("\nKapıyı açtın... ama o peşinde!")

    can, kazandi = oda2(can)

    if kazandi and can > 0:
        print("\n🏆 KAÇTIN! HAYATTA KALDIN!")
    else:
        print("\n💀 O SENİ YAKALADI. OYUN BİTTİ.")
        


oyun_baslat()
"NÖron_1" = """

def topla(n):
    def carp(x):
        return x*n
    return carp

"""

"Nöron_2" = """

import time
from functools import wraps

def sure_olcer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        baslangic = time.perf_counter()
        sonuc = func(*args, **kwargs)
        bitis = time.perf_counter()
        print(f"[{func.__name__}] işlemi {bitis - baslangic:.4f} saniye sürdü.")
        return sonuc
    return wrapper

@sure_olcer
def agir_islem():
    time.sleep(1.5) # Simülasyon: 1.5 saniye süren bir iş
    return "İşlem Tamamlandı"

agir_islem()

"""

"Nöron_3" = """

# Kendi tanımladığın basit bir decorator
def merhaba_de(func):
    def wrapper():
        print("Hazırlanıyor...")
        func()
    return wrapper

@merhaba_de  # Import gerekmez, çünkü yukarıda tanımlı
def selam():
    print("Selam!")

------------------------------------------------------------------


from functools import wraps, lru_cache

@lru_cache(maxsize=32) # Import şart
def agir_hesaplama(n):
    return n * n


"""

"Nöron_4" = """



from functools import wraps

def rol_gereklidir(istenen_rol):
    def decorator(func):
        @wraps(func)
        def wrapper(kullanici_rolu, *args, **kwargs):
            if kullanici_rolu != istenen_rol:
                return f"HATA: Bu işlem için '{istenen_rol}' yetkisi lazım, sende '{kullanici_rolu}' var."
            return func(kullanici_rolu, *args, **kwargs)
        return wrapper
    return decorator

@rol_gereklidir("admin")
def veritabanini_sifirla(rol):
    return "Veritabanı başarıyla sıfırlandı."

print(veritabanini_sifirla("user"))  # Hata verir
print(veritabanini_sifirla("admin")) # Başarılı olur



"""


"Nöron_5" = """


from functools import wraps

def onbellek(func):
    hafiza = {} # Closure sayesinde veriler burada saklanır
    @wraps(func)
    def wrapper(*args):
        if args in hafiza:
            print(f"Bunu zaten biliyorum ({args}), hafızadan getiriliyor...")
            return hafiza[args]
        
        sonuc = func(*args)
        hafiza[args] = sonuc
        return sonuc
    return wrapper

@onbellek
def faktoriyel(n):
    if n == 0: return 1
    return n * faktoriyel(n-1)

print(faktoriyel(5)) # İlk kez hesaplar
print(faktoriyel(5)) # Hafızadan getirir (tekrar hesaplamaz)


"""


"Nöron_6" = """


from functools import wraps

def hata_yakalayici(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"DİKKAT: '{func.__name__}' fonksiyonunda hata oluştu: {e}")
            return None
    return wrapper

@hata_yakalayici
def bolme_yap(a, b):
    return a / b

print(bolme_yap(10, 2))
print(bolme_yap(10, 0)) # Normalde çökerdi ama decorator sayesinde hata mesajı verir


"""



"Nöron_7" = """


def toplama_yap(*args):
    # args burada bir tuple: (10, 20, 30)
    return sum(args)

print(toplama_yap(10, 20))         # Çıktı: 30
print(toplama_yap(5, 10, 15, 20))  # Çıktı: 50


"""



"Nöron_8" = """

def kullanici_bilgisi(**kwargs):
    # kwargs burada bir dict: {"ad": "Can", "yas": 25}
    for anahtar, deger in kwargs.items():
        print(f"{anahtar}: {deger}")

kullanici_bilgisi(ad="Can", soyad="Yılmaz", sehir="İstanbul")


"""



"Nöron_9" = """

meyveler = ["Elma", "Armut", "Muz"]

# Listeyi bir iterator'a dönüştürüyoruz
yineleyici = iter(meyveler)

print(next(yineleyici))  # Çıktı: Elma
print(next(yineleyici))  # Çıktı: Armut
print(next(yineleyici))  # Çıktı: Muz
# print(next(yineleyici))  # Hata: StopIteration (Bitti!)


"""

"Nöron_10" = """

meyveler = ["Elma", "Armut", "Muz"]

# Listeyi bir iterator'a dönüştürüyoruz
yineleyici = iter(meyveler)

print(next(yineleyici))  # Çıktı: Elma
print(next(yineleyici))  # Çıktı: Armut
print(next(yineleyici))  # Çıktı: Muz
# print(next(yineleyici))  # Hata: StopIteration (Bitti!)


"""


"Nöron_11" = """

class KattakiSayilar:
    def __init__(self, limit):
        self.limit = limit
        self.sayac = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.sayac < self.limit:
            sonuc = self.sayac
            self.sayac += 1
            return sonuc
        else:
            raise StopIteration

sayilar = KattakiSayilar(3)
for s in sayilar:
    print(s)  # 0, 1, 2 basar.


"""


"Nöron_12" = """

class Toplayici:
    def __init__(self, n):
        self.n = n
    def __call__(self, x):
        return self.n + x

ekle_bes = Toplayici(5)
print(ekle_bes(10)) # Çıktı: 15 (Nesne fonksiyon gibi çağrıldı)


"""

"Nöron_13" = """


class Kitap:
    def __init__(self, isim, yazar):
        self.isim = isim
        self.yazar = yazar

    def __str__(self):
        # Son kullanıcı için şık ve sade bir görünüm
        return f"'{self.isim}' - {self.yazar}"

    def __repr__(self):
        # Geliştirici için nesneyi yeniden oluşturabilecek netlikte bilgi
        return f"Kitap(isim='{self.isim}', yazar='{self.yazar}')"

# Nesneyi oluşturalım
yeni_kitap = Kitap("Nutuk", "Mustafa Kemal Atatürk")


"""


"Nöron_14" = """

class Kitaplik:
    def __init__(self):
        self.kitaplar = ["Nutuk", "Suç ve Ceza", "Sefiller"]
    def __getitem__(self, index):
        return self.kitaplar[index]

arsiv = Kitaplik()
print(arsiv[1]) # Çıktı: Suç ve Ceza

"""


"Nöron_15" = """

class A: pass
class B(A): pass
class C(A): pass
class D(B, C): pass

print(D.mro())
# Sıralama: D -> B -> C -> A -> object


"""


"Nöron_16" = """

from abc import ABC, abstractmethod

class OdemeSistemi(ABC):
    @abstractmethod
    def odeme_yap(self, tutar):
        pass

class KrediKarti(OdemeSistemi):
    def odeme_yap(self, tutar):
        print(f"Kredi kartı ile {tutar} TL ödendi.")

# sistem = OdemeSistemi() -> HATA! Soyut sınıftan nesne türetilemez.


"""

"Nöron_17" = """

class VeritabaniBaglantisi:
    def __enter__(self):
        print("Veritabanına bağlanıldı.")
        return self  # 'as' yanındaki değişkene bu döner

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Bağlantı güvenli bir şekilde kapatıldı.")
        # Hata olsa bile burası çalışır

with VeritabaniBaglantisi() as db:
    print("İşlem yapılıyor...")


"""


"Nöron_18" = """

from pydantic import BaseModel, EmailStr, Field

class Kullanici(BaseModel):
    id: int
    isim: str = Field(min_length=2)
    eposta: EmailStr  # Geçerli bir e-posta formatı zorunluluğu

# Doğru veri
user = Kullanici(id=1, isim="Can", eposta="can@mail.com")

# Yanlış veri (Pydantic burada ValidationError fırlatır)
# user_hata = Kullanici(id="abc", isim="C", eposta="gecersiz-mail")


"""


"Nöron_19" = """


class BuyukHarfMeta(type):
    # cls: Metasınfın kendisi
    # name: Oluşturulacak sınıfın adı (örn: "User")
    # bases: Sınıfın miras aldığı diğer sınıflar
    # dct: Sınıfın içindeki tüm değişkenler ve fonksiyonlar (sözlük yapısı)
    
    def __new__(cls, name, bases, dct):
        yeni_sozluk = {}
        for anahtar, deger in dct.items():
            if not anahtar.startswith("__"): # Sistem metodlarına dokunma
                yeni_sozluk[anahtar.upper()] = deger
            else:
                yeni_sozluk[anahtar] = deger
        
        # Değiştirilmiş sözlükle sınıfı oluştur
        return super().__new__(cls, name, bases, yeni_sozluk)

# Metasınfı kullanma:
class Personel(metaclass=BuyukHarfMeta):
    maas = 5000
    isim = "Ahmet"

p = Personel()
# print(p.maas) -> HATA VERİR! Çünkü artık adı 'MAAS' oldu.
print(p.MAAS) # Çıktı: 5000
print(p.ISIM) # Çıktı: Ahmet



"""


"Nöron_20" = """

class Personel:
    def __init__(self, isim, maas):
        self.isim = isim
        self.maas = maas
        print("Personel sınıfı __init__ çalıştı.")

class Yonetici(Personel):
    def __init__(self, isim, maas, departman):
        # Üst sınıfa (Personel) gidip isim ve maas'ı kaydetmesini istiyoruz
        super().__init__(isim, maas) 
        # Kendi ek özelliğimizi ekliyoruz
        self.departman = departman
        print("Yonetici sınıfı __init__ çalıştı.")

y = Yonetici("Can", 50000, "BT")


"""

"Nöron_21" = """


import asyncio

async def gorev(isim, sure):
    print(f"--- {isim} başlatıldı. ({sure} sn sürecek)")
    await asyncio.sleep(sure)  # I/O beklemesini simüle eder
    print(f"--- {isim} bitti!")

async def main():
    # Görevler aynı anda (eşzamanlı) başlatılır
    print("Asyncio Başlıyor...")
    await asyncio.gather(
        gorev("API İsteği 1", 3),
        gorev("API İsteği 2", 2),
        gorev("Veritabanı Sorgusu", 1)
    )

if __name__ == "__main__":
    asyncio.run(main())
# Toplam süre: En uzun süren görev kadar (3 saniye).



"""


"Nöron_22" = """

import threading
import time

def dosya_indir(dosya_adi):
    print(f"--- {dosya_adi} indiriliyor...")
    time.sleep(2)  # İndirme süresi
    print(f"--- {dosya_adi} tamamlandı.")

threads = []
dosyalar = ["Resim1.jpg", "Resim2.png", "Video.mp4"]

for d in dosyalar:
    t = threading.Thread(target=dosya_indir, args=(d,))
    threads.append(t)
    t.start()

for t in threads:
    t.join() # Tüm thread'lerin bitmesini bekle

print("Tüm indirmeler bitti.")



"""



"Nöron_23" = """

import multiprocessing
import time

def agir_hesaplama(n):
    print(f"--- {n} için hesaplama başladı...")
    # CPU'yu yoran anlamsız bir döngü
    sonuc = sum(i * i for i in range(n))
    print(f"--- {n} için hesaplama bitti.")
    return sonuc

if __name__ == "__main__":
    sayilar = [10_000_000, 11_000_000, 12_000_000]
    
    baslangic = time.perf_counter()
    
    # İşlemci çekirdeklerini kullanan bir havuz oluşturur
    with multiprocessing.Pool() as pool:
        sonuclar = pool.map(agir_hesaplama, sayilar)
    
    bitis = time.perf_counter()
    print(f"Toplam süre: {bitis - baslangic:.2f} saniye")


"""
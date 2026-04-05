Closures (Kapanışlar)

Kısa ve öz söyleyecek olursam iki tane fonksiyondan birinin dışa birinin iç olduğunu düşünün mesela "Nöron_1" bu örnekteki gibi içteki fonksiyon dış fonskyionun parametre veya değişkenlerine erişim sağlayabiliyor.


-----------------------------------------------------------------------------------------------------------

Decorators (Süsleyiciler):

en özet şekilde fonksiyonun temel özelliğini değiştirmeden ek özellik ekleyen sarmalayıcıdır. Sarmalayıcılar ikiye ayrılır birincisi pythonda tanımlı olanlar ikincisi ise sizin yazabildiğiniz fonksiyona bağlı sarmalyıcılar "Nöron_3" örneği üzerinden görebilirsiniz ;)

|       Kullanım Alanı      |                                    Açıklama                                      |
|---------------------------|----------------------------------------------------------------------------------|
| Loglama (Logging)         | Fonksiyon ne zaman çağrıldı, hangi parametreleri aldı?                           |
| Yetkilendirme             | Kullanıcının bu fonksiyonu çalıştırmaya izni var mı?                             |
| Zamanlama (Timing)        | Fonksiyonun çalışması ne kadar sürdü? (Performans ölçümü)                        |
| Önbelleğe                 | Alma (Caching)Aynı sonuçlar için fonksiyonu tekrar çalıştırma, hafızadan getir.  |
| Doğrulama (Validation)    | Gelen argümanlar istenen tipte veya aralıkta mı?                                 |

zaman ölçümü süsleyicisi "Nöron_2" de gösterilmiştir. Yetki kontrolü içinde "Nöron_4" örneğine bakabilirsiniz bu örnekteki sarmalayıcı argüman alan sarmalayıcılara iyi bir örnektir. "Nöron_5" ise aynı argümanlarla tekrar tekrar çağrılan fonksiyonların sonucunu hatırlar (cache), Özellikle ağır matematiksel işlemlerde performansı devasa artırır. Hata yönetimi ve loglamada ise "Nöron_6" iyi bir örnektir ;)

-----------------------------------------------------------------------------------------------------------

*args (Non-Keyword Arguments)
"Arguments" kelimesinin kısaltmasıdır. Baştaki yıldız (*) işareti, gelen tüm isimsiz değerleri bir tuple (demet) içinde toplar.

Ne zaman kullanılır? Fonksiyona 2 tane mi yoksa 200 tane mi değer gönderileceği belli değilse.

Mantığı: Sıralı dizilmiş elemanları paketler. ("Nöron_7")

-----------------------------------------------------------------------------------------------------------

**kwargs (Keyword Arguments)
"Keyword Arguments" kelimesinin kısaltmasıdır. Çift yıldız (**) işareti, fonksiyona isim belirterek gönderilen tüm değerleri bir sözlük (dict) içinde toplar.

Ne zaman kullanılır? Fonksiyona değişken isimleriyle birlikte veri göndermek istediğinde.

Mantığı: Anahtar-Değer (Key-Value) çiftlerini paketler.("Nöron_8")

-----------------------------------------------------------------------------------------------------------
Iterable (Gezilebilir): Üzerinde döngü kurulabilen her şeydir (Liste, String, Sözlük). Kendi başına bir Iterator değildir ama bir Iterator üretiyebilir.

Iterator (Yineleyici): Gezinme işlemini bizzat yapan, "sıradaki eleman nedir?" sorusuna cevap veren nesnedir.

__iter__(): Nesnenin kendisini döndürür. Nesneyi "üzerinde gezilebilir" (iterable) hale getirir.("Nöron_9"),("Nöron_10"),("Nöron_11")

__next__(): Koleksiyondaki bir sonraki elemanı döndürür. Eğer eleman bittse StopIteration hatası fırlatır.("Nöron_9"),("Nöron_10"),("Nöron_11")

|  Neden Kullanırız? (Avantajları)  |

-- Bellek Tasarrufu: 
    1 milyar elemanlık bir listenin hepsini RAM'e yüklemek yerine, bir Iterator ile elemanları sadece ihtiyaç duyulduğu an (on-the-fly) üreterek işleyebilirsiniz.

-- Sonsuz Seriler:
    Bir listenin sonu olmalıdır ama bir Iterator sonsuza kadar sayı üretebilir (RAM dolmadan!).

-- Temiz Kod:
    Karmaşık veri yapıları üzerinde gezinme mantığını gizleyerek for döngüsü ile basitçe kullanılmasını sağlar.

-----------------------------------------------------------------------------------------------------------------------------------------
|Kavram                |                    Ne Yapar?                                 |                          Örnek                  |
|----------------------|--------------------------------------------------------------|-------------------------------------------------|
|Iterable              |   "Bende veri var, üzerimde gezebilirsin."                   |            [1, 2, 3],"Merhaba",range(10)        |
|Iterator              |   "Sıradaki eleman bu, bir sonraki için hazır mısın?"        |            iter([1, 2, 3])                      |
|StopIteration         |   "Veri bitti, daha fazla isteme."                           |            Hata fırlatma mekanizması            |

-----------------------------------------------------------------------------------------------------------

pythonda herşey birer nesnedir demek yanlış olmaz gerçektende öyle, şimdi ilginç kullanım veya hmm diğer değişle gerçekten pratik ve karmaşık kullanımları göstermeliyim hdakdhahkdfakf neyse başlıyım ;)

Dunder (Double Underscore):
bu metodlar, nesnelerinizin Python'un yerleşik operatörleri (+, -, ==) ve fonksiyonları (len, print) ile nasıl etkileşime gireceğini belirler.

Nesneyi Fonksiyon Gibi Davranmaya Zorlamak: __call__ ("Nöron_12")

Sunum Metodları: __repr__ vs __str__:

    __str__: Kullanıcı odaklıdır. print() denildiğinde ne görüneceğini belirler.("Nöron_13")

    __repr__: Geliştirici odaklıdır. Nesnenin nasıl oluşturulduğunu gösteren "resmi" temsilidir (Hata ayıklama için kritiktir).("Nöron_13")


__getitem__ : Bu metod sayesinde nesnenize bir liste veya sözlükmüş gibi köşeli parantezle erişebilirsiniz. ("Nöron_14")


-----------------------------------------------------------------------------------------------------------




MRO (Method Resolution Order):
  Çoklu kalıtımda (Multiple Inheritance), aynı isimli bir metodun hangi sınıftan alınacağını belirleyen hiyerarşidir. Python bunun için C3 Linearization algoritmasını kullanır.

    ####
    C3 Lİnearization = Python'da özellikle Çoklu Kalıtım (Multiple Inheritance) durumlarında, bir metodun hangi sırayla aranacağını (Method Resolution Order - MRO) belirleyen algoritmaya C3 Linearization denir.


    Neden İhtiyaç Duyulur?
    Birden fazla sınıftan kalıtım alan bir sınıfınız olduğunda ve bu üst sınıfların aynı isimde metodları varsa, Python'ın hangi metodu çalıştıracağına karar vermesi gerekir. Eski yöntemler (Depth-First Search) bazı durumlarda mantıksal hatalara veya sonsuz döngülere yol açabiliyordu. C3, iki temel prensibi garanti eder:

    Yerel Öncelik Sırası (Local Precedence): Bir sınıf, miras aldığı üst sınıfların sırasını korur. class A(B, C) yazdıysanız, önce B sonra C aranır.

    Monotonluk (Monotonicity): Eğer bir sınıf B'den önce A'yı çağırıyorsa, bu sınıfın tüm alt sınıfları da aynı hiyerarşiyi korumalıdır.

    ####

  Python, metodları ararken "En Soldan Sağa" ve "Derinlemesine Değil, Genişlemesine" bir yol izler. Bir sınıfın MRO sırasını görmek için .mro() metodunu kullanılabilir.("Nöron_15")


-----------------------------------------------------------------------------------------------------------


Abstract Base Classes (ABC):
    Python'da saf "Interface" kavramı yoktur, bunun yerine abc modülü kullanılır. ABC'ler, alt sınıfların belirli metodları mutlaka uygulamasını (implement) zorunlu kılan iskelet yapılardır. ("Nöron_16")

Neden Kullanılır?
    Mimari Disiplin: Ekipteki herkesin aynı metod isimlerini kullanmasını sağlar.

    Hata Önleme: Soyut metodları tanımlamayan bir alt sınıftan nesne üretilmesine Python izin vermez.


-----------------------------------------------------------------------------------------------------------


Context Managers (Bağlam Yöneticileri):
    with bloğu, Python'da "kaynak yönetimi" (resource management) demektir. Dosya açmak, veritabanına bağlanmak veya bir kilidi (lock) serbest bırakmak gibi işlemler bittiğinde kaynağın otomatik olarak kapatılmasını garanti eder.

__enter__ ve __exit__: Bir nesneyi with bloğunda kullanabilmek için bu iki dunder metodu tanımlamalısınız:

    __enter__: Kaynağı hazırlar (dosyayı açar, bağlantıyı kurar).("Nöron_17")

    __exit__: İş bittiğinde (veya bir hata oluştuğunda) temizlik yapar (dosyayı kapatır).("Nöron_17")

-----------------------------------------------------------------------------------------------------------

Type Hinting & Pydantic:
    Python dinamik bir dildir, ancak büyük projelerde bu durum "çalışma zamanı hatalarına" yol açar. Type Hinting, hangi değişkenin hangi tipte olması gerektiğini açıkça belirtir. Pydantic ise bunu bir adım öteye taşıyarak veriyi doğrular (validation).

Neden Kullanılır?
    Hata Ayıklama: IDE'niz (VS Code, PyCharm) yanlış tip gönderdiğinizde sizi anında uyarır.("Nöron_18")

    Otomatik Doğrulama: Pydantic, gelen verinin (örneğin bir API'den gelen JSON) beklenen formatta olup olmadığını kontrol eder; değilse hata fırlatır.("Nöron_18")

-----------------------------------------------------------------------------------------------------------


Metaclasses (Metasınıflar):
    Python'da her şey bir nesnedir; sınıflar bile. Sınıfları oluşturan "şablonlara" ise Metaclass denir. Standart olarak tüm sınıflar type metasınıfından üretilir.("Nöron_19")

Sınıf Oluşturan Sınıf: type
    Bir metasınıf yazarak, o metasınıfı kullanan tüm sınıfların davranışlarını daha oluşturulma aşamasında (runtime öncesi) değiştirebilirsiniz.

    Kullanım Alanı:
        Tüm sınıfların belirli bir isimlendirme kuralına uymasını zorunlu kılmak veya sınıflara otomatik metodlar eklemek.

-----------------------------------------------------------------------------------------------------------

super():
    en basit tanımıyla "üst sınıfa (ebeveyn sınıfa) açılan bir kapıdır." Bir alt sınıfın, miras aldığı üst sınıftaki metodlara ve özelliklere erişmesini sağlar.("Nöron_20")

    Neden İhtiyaç Duyarız? (Mirası Devralmak)
        Diyelim ki bir Memur sınıfın var. Sonra Yonetici diye bir sınıf oluşturdun ve bu sınıf Memurdan miras alıyor. Memurun sahip olduğu isim ve maas gibi özellikleri tekrar yazmak yerine üst sınıftan çekmek istersin.

    super() kullanmanın 2 devasa avantajı vardır:

        Esneklik: Üst sınıfın ismini değiştirirsen, alt sınıflardaki tüm satırları tek tek düzeltmen gerekmez. super() otomatik olarak yeni ismi bulur.

        Çoklu Kalıtım (MRO): Eğer bir sınıf 3-4 farklı sınıftan miras alıyorsa, super() hepsinin metodlarını doğru sırayla (MRO - Method Resolution Order) çağırır. Doğrudan sınıf ismi yazarsan bu zinciri bozarsın.

-----------------------------------------------------------------------------------------------------------


Asyncio: async / await ve Event Loop
    tek bir thread içinde "bekleme" sürelerini (I/O) değerlendiren bir yapıdır. Bir API'den cevap beklerken işlemciyi boş bırakmak yerine, o sırada başka bir işe geçer.("Nöron_21")

        Event Loop (Olay Döngüsü): Sürekli dönen ve "Hangi iş bitti? Hangisine devam edebilirim?" diye kontrol eden bir merkezdir.

        Coroutines: async def ile tanımlanan özel fonksiyonlardır. await dendiği anda Python oradaki iş bitene kadar kontrolü loop'a geri verir.

        Kullanım Alanı: Web scraping, veritabanı sorguları, aynı anda binlerce kullanıcıya cevap veren chat uygulamaları (I/O yoğunluklu işler).

-----------------------------------------------------------------------------------------------------------

Multithreading vs. Multiprocessing
    Python'da eşzamanlılık (concurrency) ve paralellik (parallelism) arasındaki farkı anlamak için GIL (Global Interpreter Lock) kavramını bilmek gerekir.("Nöron_22"),("Nöron_23")

    GIL Nedir?
        Python'ın (CPython) içindeki bir "kilit" mekanizmasıdır. Bu kilit, aynı anda sadece tek bir CPU çekirdeğinin Python bytecode'u çalıştırmasına izin verir. Bu yüzden "Multithreading" yaparak işlemci performansını artıramazsınız.

|      Özellik      |         	Multithreading	                          |               Multiprocessing                                   |
|-------------------|-----------------------------------------------------|-----------------------------------------------------------------|
|Birim	            |        Thread(Hafif)	                              |         Process (Ağır)                                          |
|Bellek (RAM)	    |        Ortak bellek kullanırlar	                  |         Her birinin kendi RAM alanı vardır                      |
|GIL Etkisi	        |        GIL'e takılır (Performans artmaz)	          |         GIL'den bağımsızdır (Gerçek paralellik)                 |
|Uygun İşler        |	     I/O Yoğunluklu: Dosya okuma, ağ istekleri	  |         CPU Yoğunluklu: Veri analizi, görüntü işleme, matematik |


-----------------------------------------------------------------------------------------------------------


# bu yazı hakkında düşüncelerim skdhjksskjdfskjfkd yani eğlenceliydi güzeldi bende baya şey öğrendim faydalıydı inşallah sizlerede faydalı olur ;)
# Nöron dediklerimin hepsi aslında örnek anlamına geliyor eski bir alışkanlık o yüzden kullanmak istedim ;)




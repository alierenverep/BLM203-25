# BLM203-25 | Ölçüm kayıtlarını az yazmayla sıralamak

Bir IoT cihazının ölçüm tablosu üzerinde iki yerinde sıralamayı karşılaştırır. Python 3.12 ile test edildi. Harici paket gerekmez. Proje klasöründe terminal açın. Windows'ta python yerine py, Linux ve macOS'ta python3 kullanabilirsiniz.

## Çalıştırma

~~~sh
python sirala.py
python sirala.py --veri 23,23,21,24 --limit 100000
python -m unittest -v
python sirala.py --deney
~~~

İlk komut etkileşimlidir. Virgülle ayrılmış tam sayılar girin. İlk sayı negatifse komut satırında --veri=-3,1,0 biçimini kullanın. --limit pozitif bir tam sayıdır ve tek veri kümesinin ömür hesabında kullanılır. Deney komutu ham.csv ve ozet.csv dosyalarını geçerli dizinde yeniden oluşturur.

## Terminal demosu

Girdi 23,23,21,24 için çıktı aşağıdadır. Her çiftte soldaki sayı başlangıç konumundan gelen kayıt kimliği, sağdaki sıcaklıktır.

~~~
selection 3:21 2:23 1:23 4:24
Karşılaştırma=6  Yazma=2  En yoğun yuva=1
Kayıtlar doğrulandı. Tam tur: 100000
insertion 3:21 1:23 2:23 4:24
Karşılaştırma=4  Yazma=3  En yoğun yuva=1
Kayıtlar doğrulandı. Tam tur: 100000
~~~

## Çalışma mantığı

1. sirala.py kayıtları (kimlik, ölçüm) çiftleri olarak üretir. Her yöntem aynı dizinin ayrı kopyasında çalışır.
2. Selection kalan en küçük ölçümü bulur ve gerekirse iki yuvayı takas eder. Insertion daha büyük kayıtları sağa kaydırır ve eldeki kaydı yalnızca konumu değişince yazar. Eşit anahtarları kaydırmaz.
3. Sayac yalnızca ölçüm karşılaştırmalarını ve ana diziye yapılan kayıt atamalarını sayar. Geçici değişkenler RAM'dedir. dogrula sıralı olmayı, uzunluğu, benzersiz giriş kimliklerini ve kimlik-ölçüm eşleşmelerini denetler.
4. Aynı yazma deseni tekrarlanırsa ilk yuvanın bütçesi dolana kadar tamamlanabilen tur sayısı, bütçenin en yoğun yuvadaki yazma sayısına tam bölümüyle bulunur. Veri yükleme, silme, aşınma dengeleme ve fiziksel gecikme modellenmez. Sıfır yazmada sıralama bu bütçeyi tüketmez.

## Deney ve testler

uret fonksiyonu 20325 + n tohumunu kullanır. Rastgele permütasyon, n // 20 ayrık komşu takası, ters sıra ve 0–7 arası tekrarlı anahtarlar için n = 100, 500, 1000 denenir. Isınmadan sonra yöntem sırası dönüşümlüdür. ham.csv içinde 168 süre nanosaniye, ozet.csv içinde medyan ve uçlar milisaniye cinsindendir. Sonuçlar bilgisayara göre değişir. test_sirala.py içindeki 13 testten sonuncusu 729 farklı diziyi de tarar. Hazır sıralama sadece testte referans olarak kullanılır.

Kod, testler ve dokümantasyon OpenAI ChatGPT desteğiyle hazırlanmıştır.

## Masaüstü uygulaması

Windows üzerinde Tkinter içeren Python 3.12 kuruluysa Uygulama.pyw dosyasına çift tıklayın. Alternatif olarak terminalde python Uygulama.pyw komutunu çalıştırın. Ek paket gerekmez. Ölçümleri ve yuva başına yazma bütçesini girip Karşılaştır düğmesine basın. Hazır veri düğmeleri 100 kayıt oluşturur ve sonuçları otomatik gösterir. Masaüstünde tek çalışma süresi gösterilir. Yedi tekrarlı deney için komut satırında python sirala.py --deney komutunu kullanın.

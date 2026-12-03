# Proje İlerlemesi

## Tamamlanan görevler

- [x] Aşama 1. Ödev PDF'si incelendi ve zorunlu ister listesi hazırlandı.
- [x] Paketler, ortak modeller, algoritma ve destek modülü şablonları, dokümantasyon ve CSV başlığı oluşturuldu.
- [x] Proje mevcut üst dizin Git deposu içinde konumlandırıldı.
- [x] Python 3.14.5 sanal ortamı ve Matplotlib kuruldu. Matplotlib'in bellek içinde PNG üretebildiği doğrulandı.
- [x] Python dosyaları Python 3.11 sözdizimiyle denetlendi ve modüller içe aktarıldı. `unittest` tamamlanmamış doğruluk testi şablonunu keşfetti ve beklenen şekilde atladı.
- [x] Aşama 2. `algorithms/brute_force.py` içinde bit maskeleme ile kaba kuvvet (`solve`) uygulandı; küçük el örnekleri, boş girdi ve sıfır kapasite ile doğrulandı.
- [x] Aşama 3. `algorithms/greedy.py` içinde değer/ağırlık oranına göre açgözlü çözüm (`solve`) uygulandı; uç durumlar ve en iyi çözümden sapma gösteren karşı örnek (`90` vs `60`) kaba kuvvetle doğrulandı.
- [x] Aşama 4. `algorithms/backtracking.py` içinde kapasite ve kesirli sırt çantası üst sınır budamalı geri izleme (`solve`) uygulandı; el örnekleri, uç durumlar ve 50 rastgele örnekte kaba kuvvetle birebir eşleştiği doğrulandı.
- [x] Aşama 5. `algorithms/dp_top_down.py` içinde belleklemeli (memoization) dinamik programlama ve seçim geri çıkarımı uygulandı; 50 rastgele örnekte kaba kuvvetle tam eşleşme ve `n = 1000, W = 1000` özyineleme derinliği doğrulandı. Elle deneme için `deneme.py` ve `test_calistir.bat` eklendi.
- [x] Aşama 6. `algorithms/dp_bottom_up.py` içinde tablolu (tabulation) dinamik programlama ve seçim geri çıkarımı uygulandı; 50 rastgele örnekte kaba kuvvetle ve `n = 1000, W = 1000` örneğinde Top-Down DP ile tam eşleşme doğrulandı. Beş algoritmanın tamamı tamamlandı.
- [x] Aşama 7. `utils/data_generator.py` içinde yerel `random.Random(seed)` ile ilişkisiz (`uncorrelated`) ve güçlü ilişkili (`strongly_correlated`) tekrarlanabilir veri üretimi uygulandı ve doğrulandı.

## Devam eden görevler

- Bu kayıtta aktif geliştirme görevi yok.

## Bekleyen görevler

- [ ] Aşama 8. Otomatik doğruluk testleri (`tests/test_correctness.py`).
- [ ] Aşamalar 9–10. Ölçümler, grafikler ve deneysel analiz.
- [ ] Aşama 11. Gerçek komponent verisi, fayda puanları ve çözüm karşılaştırması.
- [ ] Aşama 12. Kuramsal analiz, rapor ve sözlü anlatım.

## Alınan teknik kararlar

- Her çözücü `solve(items, capacity)` imzasını ve ortak `Result` modelini kullanacak. `Item` nesneleri değişmez ve tamsayı kimlik taşır. Sonuçta seçilen `Item` nesnelerinin listesi tutulur.
- Çalışma süresi, çözücü çağrısı çevresinde ölçülecek.
- Robotik uygulamasında CSV fiyatı TL cinsinden tutulacak. Çözüm girdisindeki fiyat ve bütçe tamsayı kuruş olacak.

## Karşılaşılan sorunlar ve teknik riskler

- Bu Windows çalışma dizininin uzunluğu, sanal ortama paket kurarken yol sınırına takıldı. Uzun yol önekiyle proje içindeki sanal ortam kullanılabilir.
- En büyük `n` değerlerinde Top-Down DP'nin özyineleme derinliği Python sınırına yaklaşabilir. Etki Aşama 5 ve 9'da doğrulanacak.
- Büyük `n` ve `W` değerlerinde DP tablolarının gerçek bellek maliyeti ayırma ve ölçüm aşamalarında değerlendirilecek.

## Bir sonraki adım

Aşama 8'de `tests/test_correctness.py` içinde `n ≤ 20` olan en az 100 rastgele örnekte kaba kuvveti referans alan `unittest` doğruluk testlerini yaz ve çalıştır.

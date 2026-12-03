# Proje İlerlemesi

## Tamamlanan görevler

- [x] Aşama 1. Ödev PDF'si incelendi ve zorunlu ister listesi hazırlandı.
- [x] Paketler, ortak modeller, algoritma ve destek modülü şablonları, dokümantasyon ve CSV başlığı oluşturuldu.
- [x] Proje mevcut üst dizin Git deposu içinde konumlandırıldı.
- [x] Python 3.14.5 sanal ortamı ve Matplotlib kuruldu. Matplotlib'in bellek içinde PNG üretebildiği doğrulandı.
- [x] Python dosyaları Python 3.11 sözdizimiyle denetlendi ve modüller içe aktarıldı. `unittest` tamamlanmamış doğruluk testi şablonunu keşfetti ve beklenen şekilde atladı.
- [x] Aşama 2. `algorithms/brute_force.py` içinde bit maskeleme ile kaba kuvvet (`solve`) uygulandı; küçük el örnekleri, boş girdi ve sıfır kapasite ile doğrulandı.
- [x] Aşama 3. `algorithms/greedy.py` içinde değer/ağırlık oranına göre açgözlü çözüm (`solve`) uygulandı; uç durumlar ve en iyi çözümden sapma gösteren karşı örnek (`90` vs `60`) kaba kuvvetle doğrulandı.

## Devam eden görevler

- Bu kayıtta aktif geliştirme görevi yok.

## Bekleyen görevler

- [ ] Aşamalar 4–6. Kalan üç çözüm işlevinin (Backtracking, Top-Down DP, Bottom-Up DP) öğrenci tarafından uygulanması.
- [ ] Aşamalar 7–8. Veri üretimi ve otomatik doğruluk testleri.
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

Aşama 4'te `algorithms/backtracking.py` içindeki `solve` işlevini yaz. Kapasite budamasını ve kesirli sırt çantası üst sınır budamasını ekle, küçük örneklerde en iyi değerin kaba kuvvetle eşleştiğini doğrula.

# Ödev İsterleri

Kaynak [Algoritma Analizi ödev yönergesi, Konu 2](../../AA_Proje_Konu2_Sirt_Cantasi_Problemi.docx.pdf).

## PDF'deki zorunlu isterler

### Problem ve algoritmalar (s. 1, §1–3)

- [x] Tamsayı ağırlıklı ve değerli `n` nesne için tek bir `W` kapasiteli 0/1 sırt çantası problemini modelle. Her nesne için seçme veya seçmeme kararı ver.
- [x] Kaba kuvvetle tüm alt kümeleri dene.
- [x] Değer/ağırlık oranına göre açgözlü seçim yap.
- [x] Budamalı geri izlemeyi uygula ve kesirli sırt çantası çözümünü üst sınır olarak kullan.
- [x] Dinamik programlamayı yukarıdan aşağı belleklemeli (memoization) ve aşağıdan yukarı tablolu (tabulation) olarak gerçekleştir.
- [x] Tek bir uygulama dili seç. PDF'nin izin verdiği C, C++, Java ve Python arasından Python seçildi. PDF hazır optimizasyon kütüphanelerine yalnızca sonuç doğrulamada izin veriyor.

PDF'nin kapsam dışında bıraktığı konular çoklu çanta, sınırsız sırt çantası ve yaklaşım şemalarıdır.

### Girdiler ve deney parametreleri (s. 1, §3–4)

- [ ] İlişkisiz (uncorrelated) girdide ağırlığı 1–100, değeri 1–1000 aralığından bağımsız tamsayılar olarak üret.
- [ ] Güçlü ilişkili (strongly correlated) girdide ağırlığı 1–100 aralığından seç ve değeri `ağırlık + 10` olarak belirle.
- [ ] Belirtilen nesne sayılarını `n = 100, 250, 500, 1000` ve kapasiteleri `W = 1000, 2500, 5000, 10000` kullan. Kaba kuvveti `n ≤ 25`, geri izlemeyi `n ≤ 50` ile sınırla.
- [ ] Her uygun (yaklaşım, girdi türü, `n`) üçlüsü için en az 5 tekrar yap.

### Otomatik doğruluk testleri (s. 1, §4)

- [ ] Her biri `n ≤ 20` olan en az 100 rastgele örnekle otomatik test çalıştır.
- [ ] Kaba kuvveti referans al ve geri izleme ile iki DP sürümünün en iyi değerlerini referans değerle karşılaştır.

### Deneysel analiz (s. 1, §2 ve §4)

- [ ] Çalışma sürelerini ve açgözlü çözümün en iyi değerden yüzde sapmasını ölç.
- [ ] Her girdi türü için süre–`n` grafiği çiz ve girdi türlerine göre sonuçları karşılaştır.
- [ ] Ölçülen sürelerin öngörülen fonksiyonlara (`2^n`, `nW`, `n log n`) oranlarını tablo halinde ver.
- [ ] Kaba kuvvetin hangi `n` değerinden sonra kullanılamaz hale geldiğini ve açgözlü çözümün ne zaman tercih edilebileceğini tartış. Üstel ve sözde polinom davranışı somut girdilerle karşılaştır.

### Kuramsal analiz (s. 1, §2 ve §4)

- [ ] Dört yaklaşım için sözde kod, zaman karmaşıklığı, ek bellek gereksinimi ve en iyi çözüm garantisini gerekçeleriyle ver.
- [ ] DP alt problemini ve yineleme bağıntısını yaz. En iyi alt yapı (optimal substructure) özelliğini gerekçelendir.
- [ ] DP'nin zaman ve bellek karmaşıklığı için `Θ(nW)` ifadesini gerekçelendir. Bunun girdi boyutuna göre neden polinom sayılmadığını açıkla.
- [ ] Açgözlü seçimin en iyi çözümü kaçırdığı bir karşı örneği kendi cümlelerinle açıkla.
- [ ] Aynı seçim kuralının kesirli sırt çantasında neden en iyi sonucu verdiğini ve geri izlemede üst sınır olarak nasıl kullanıldığını açıkla.

### Gerçek uygulama, rapor ve teslim (s. 1, §3 ve s. 2, §5–8)

- [ ] En az 30 gerçek seçenek içeren bir seçim problemi modelle ve en iyi çözümle açgözlü çözümü karşılaştır.
- [ ] Teslim için ödev raporunu ve yazılımı/kodu hazırla. Rapor; kapak sayfası, içindekiler, giriş, yöntem, bulgular, sonuç ve kaynakça bölümlerini içersin.
- [ ] Çalışmayı bireysel ve özgün hazırla. Yararlanılan kaynakları ve yapay zekânın kaynağını ve kullanım biçimini belirt. Algoritma kodlarını, analizleri ve yorumları öğrenci olarak hazırla.
- [ ] Değerlendirmedeki sözlü anlatıma hazırlan. Ağırlıklar kuramsal analiz %15, gerçekleme ve otomatik testler %15, deneysel çalışma ve yorum %15, uygulama %15, rapor ve sözlü anlatım %40.

## Projede ayrıca uygulanacak ölçütler

- [x] Algoritmalar için ortak `Item` ve `Result` modellerini ve `solve(items, capacity)` arayüzünü tanımla.
- [x] Geri izlemede kapasiteyi aşan dalları ve üst sınırla elenen dalları buda.
- [ ] Her deney koşulunda en az 5 tekrar yap. Aynı koşul ve tekrar için algoritmalara aynı nesne listesini ver ve rastgelelik tohumunu kaydet.
- [ ] Çalışma süresini algoritma dışında `time.perf_counter()` veya `time.perf_counter_ns()` ile ölç. Ölçümleri, en iyi değeri, açgözlü değeri ve yüzde sapmayı CSV'de sakla.
- [ ] Testlerde seçimin kapasiteyi aşmadığını ve her nesnenin en fazla bir kez seçildiğini doğrula. Açgözlü seçimi geçerlilik açısından test et.
- [ ] Kuramsal bölümde örtüşen alt problemleri (overlapping subproblems) işle.
- [ ] Robotik uygulamasında seçenek olarak komponenti, ağırlık olarak fiyatı, değer olarak öğrencinin belirlediği fayda puanını ve kapasite olarak satın alma bütçesini kullan. Fiyatları gerçek kaynaklardan topla ve fayda puanı ölçütlerini kaydet.
- [x] Python 3.11 veya üzerini, `unittest` şablonunu, Matplotlib bağımlılık bildirimini ve Git deposunu hazırla. Projede optimizasyon kütüphanesi kullanımından kaçın.

## İsteğe bağlı deney önerisi

- Kaba kuvvet ve geri izleme için kendi üst sınırları içinde ek küçük `n` değerleri belirlenebilir. Bu boyutlar deney planında ekipman ve süreye göre seçilebilir.

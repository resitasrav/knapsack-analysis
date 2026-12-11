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
- [x] Aşama 8. `tests/test_correctness.py` içinde uç durumlar, karşı örnek ve 102 rastgele örnekte (`n ≤ 20`, iki veri türü) `brute_force` referanslı otomatik doğruluk testleri uygulandı; `unittest discover -v` 3.45 saniyede `OK` verdi.
- [x] Aşama 9. `utils/metrics.py` ve `experiments/benchmark.py` uygulandı; iki veri türü, 16 `(n, W)` koşulu ve 5 tekrarla toplam 630 ölçüm `results/benchmark_results.csv` dosyasına kaydedildi. Kesin algoritmalar tüm satırlarda birebir eşleşti.
- [x] Aşama 10. `experiments/plot_results.py` tamamlandı; `results/graphs/` altına 4 yüksek çözünürlüklü PNG grafiği (`runtime_vs_n_uncorrelated.png`, `runtime_vs_n_strongly_correlated.png`, `pseudo_polynomial_n250.png`, `greedy_deviation.png`) ve `results/ratio_tables.md` kuramsal oran tabloları üretildi.
- [x] Aşama 11. `application/components.csv` (50 gerçek robotik komponent, fiyat, fayda puanı, kaynak URL ve tarih) ve projenin doğrulanmış `greedy`/`dp_bottom_up` çözücülerini kullanan `application/budget_selection.py` tamamlandı; `127.218 TL` (`3453` vs `3478`, `+25` fayda, `%0.72` sapma) ve `25.000 TL` (`2084` vs `2116`, `+32` fayda, `%1.51` sapma) bütçelerinde doğrulandı.
- [x] Aşama 12A–12B. Kuramsal analiz (`docs/THEORY.md`) ve tam ödev raporu (`docs/report.md` — tüm kuram, 5 sözde kod, 102 doğruluk testi, 630 ölçüm, 4 grafik, iki veri türü oran tabloları, 50 ürünlü robotik uygulaması, tartışma, kaynakça ve yapay zekâ beyanı) tamamlandı.
- [x] Aşama 12C. Baskıya hazır 14 sayfalık PDF raporu (`teslim/23360859080_Resit_Asrav_Rapor.pdf`), temiz kod paketi (`teslim/23360859080_Resit_Asrav_Kod.zip`), etkileşimli canlı sunum aracı (`canli_demo.py`, `canli_demo.bat`) ve canlı gösterim rehberi (`teslim/CANLI_SUNUM_REHBERI.md`) hazırlandı.

## Devam eden görevler

- Tüm aşamalar (1–12) tamamlandı; teslim ve bilgisayar başında canlı gösterime hazır.

## Bekleyen görevler

- Tüm teknik geliştirme, deney, uygulama ve rapor yazım aşamaları tamamlandı.

## Alınan teknik kararlar

- Her çözücü `solve(items, capacity)` imzasını ve ortak `Result` modelini kullanacak. `Item` nesneleri değişmez ve tamsayı kimlik taşır. Sonuçta seçilen `Item` nesnelerinin listesi tutulur.
- Çalışma süresi, çözücü çağrısı çevresinde ölçülecek.
- Robotik uygulamasında CSV fiyatı ve bütçe, tüm 50 ürün fiyatı tam sayı TL olduğu için doğrudan tamsayı TL olarak kullanıldı.

## Karşılaşılan sorunlar ve teknik riskler

- Bu Windows çalışma dizininin uzunluğu, sanal ortama paket kurarken yol sınırına takıldı. Uzun yol önekiyle proje içindeki sanal ortam kullanılabilir.
- En büyük `n` değerlerinde Top-Down DP'nin özyineleme derinliği Python sınırına yaklaşabilir. Etki Aşama 5 ve 9'da doğrulanacak.
- Büyük `n` ve `W` değerlerinde DP tablolarının gerçek bellek maliyeti ayırma ve ölçüm aşamalarında değerlendirilecek.

## Bir sonraki adım

`teslim/` klasöründeki PDF raporu ve kod ZIP paketini teslim et; sınıfta bilgisayar başında `canli_demo.bat` ile canlı gösterim yap.

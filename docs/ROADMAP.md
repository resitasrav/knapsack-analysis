# Geliştirme Yol Haritası

| Aşama | Amaç | Görevler | Bağımlılık | Tamamlanma ölçütü |
|---|---|---|---|---|
| 1. Proje altyapısı | Ortak geliştirme yapısını kurmak | Modelleri, modül şablonlarını, sanal ortamı, belgeleri ve Git yapısını hazırla | Ödev PDF'si ve Python 3.11+ | Dosyalar yerinde, modüller içe aktarılabiliyor ve eksik işlevler açıkça belirtiliyor |
| 2. Brute Force | Küçük girdiler için en iyi değeri veren referans çözücüyü elde etmek | Tüm alt kümeleri değerlendir, en iyi geçerli seçimi `Result` ile döndür, örnekleri elle doğrula | Aşama 1 | Küçük el örnekleri, boş girdi ve sıfır kapasite beklenen sonuçları veriyor |
| 3. Greedy | Açgözlü çözümü uygulamak | Değer/ağırlık oranına göre seç, elde edilen sonucu ve bir karşı örneği incele | Aşama 1; karşılaştırma için 2 | Seçimler geçerli ve bir karşı örnekte en iyi değerden fark gösteriliyor |
| 4. Backtracking ve budama | Budamalı kesin çözücüyü uygulamak | Kapasite ve kesirli üst sınır budamalarını ekle, küçük girdileri karşılaştır | Aşama 2 | İki budama etkin ve küçük örneklerin en iyi değerleri kaba kuvvetle eşleşiyor |
| 5. Top-Down Dynamic Programming | Belleklemeli kesin çözücüyü uygulamak | Alt problemleri ve seçim geri çıkarımını uygula, özyineleme derinliğini değerlendir | Aşama 2 | Küçük örneklerin en iyi değerleri kaba kuvvetle eşleşiyor ve seçimler geçerli |
| 6. Bottom-Up Dynamic Programming | Tablolu kesin çözücüyü uygulamak | Tabloyu ve seçim geri çıkarımını uygula, bellek tüketimini değerlendir | Aşama 2 | Küçük örneklerin en iyi değerleri kaba kuvvetle eşleşiyor ve seçimler geçerli |
| 7. Veri üretimi | İki girdi türünü tekrarlanabilir üretmek | Aralıkları, dağılımları, benzersiz kimlikleri ve tohum parametresini uygula | Aşama 1 | Her iki dağılım aralıkları sağlıyor ve aynı parametreler girdiyi yeniden üretiyor |
| 8. Otomatik doğruluk testleri | Kesin çözücülerin eşdeğerliğini ve seçimlerin geçerliliğini sınamak | En az 100 adet `n ≤ 20` örnekte değerleri ve seçimleri `unittest` ile denetle | Aşamalar 2–7 | Kesin çözücüler referansla eşleşiyor. Seçimler kapasite ve tekil seçim kuralına uyuyor |
| 9. Performans deneyleri | Karşılaştırılabilir ölçümler toplamak | Ortak girdileri, boyut sınırlarını ve tekrarları uygula. Süreleri ve değerleri CSV'ye yaz | Aşamalar 2–8 | Uygun deney koşullarında en az 5 tekrar, tohumlar, süreler, çözüm değerleri ve sapmalar kaydedildi |
| 10. Grafikler ve deneysel analiz | Ölçümleri kuramsal beklentilerle karşılaştırmak | Süre–`n` grafiklerini ve kuramsal fonksiyonlara oran tablolarını hazırla. Bulguları yorumla | Aşama 9 | Her girdi türü için grafik, oran tablosu ve öğrenci yorumu var |
| 11. Gerçek hayat uygulaması | Bütçeli robotik komponent seçimini modellemek | En az 30 gerçek seçenek ve fiyat kaynağı topla, puanlama ölçütlerini belirle, çözümleri karşılaştır | Aşama 3 ve en az bir doğrulanmış kesin DP çözücüsü | Gerçek veriler kayıtlı ve aynı bütçedeki açgözlü ve en iyi seçimler karşılaştırıldı |
| 12. Rapor ve sözlü anlatım hazırlığı | Özgün raporu, kodu ve sunum hazırlığını tamamlamak | Kuramı, deneyleri ve uygulamayı yaz. Kaynakları ve yapay zekâ kaydını ekle. Anlatımı hazırla | Aşamalar 2–11 | Rapor gerekli bölümleri içeriyor, kod teslim edilebilir ve anlatım hazırlanmış |

Sonraki aşamaya geçmeden önce öğrenci ilgili aşamanın kodunu veya analizini tamamlar.

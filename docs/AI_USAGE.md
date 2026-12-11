# Yapay Zekâ Kullanım Kaydı

Her kullanım için tarih, araç veya kaynak, amaç, kullanım biçimi ve öğrencinin kontrolü kaydedilir. Algoritma kodları, analizler ve yorumlar öğrenciye aittir.

| Tarih | Aşama | Kullanım türü | Araç veya kaynak | Amaç ve kullanım biçimi | Öğrenci kontrolü |
|---|---|---|---|---|---|
| 2026-11-27 | 1. Proje altyapısı | Altyapı oluşturma | OpenAI Codex | Ödev PDF'sini okumak, modül şablonları ve ortak modelleri hazırlamak, proje belgelerini düzenlemek | İnceleme bekleniyor |
| 2026-12-04 | 2. Brute Force | Kavram öğrenme / Kod inceleme | Antigravity (Gemini) | Kaba kuvvet yaklaşımını gözden geçirmek, öğrencinin yazdığı bit maskeleme kodunu `solve` arayüzüne uyarlamak ve el örnekleriyle doğrulamak | Öğrenci kodu yazdı ve doğrulama sonuçlarını inceledi |
| 2026-12-04 | 3. Greedy | Kavram öğrenme / Kod inceleme | Antigravity (Gemini) | Değer/ağırlık oranına göre açgözlü yaklaşımı ve karşı örneği incelemek, öğrencinin yazdığı kodu `solve` arayüzüne uyarlayıp doğrulamak | Öğrenci kodu yazdı ve kaba kuvvet karşılaştırmasını inceledi |
| 2026-12-04 | 4. Backtracking | Kavram öğrenme / Kod inceleme | Antigravity (Gemini) | Kapasite ve kesirli üst sınır budamasını incelemek, öğrencinin yazdığı geri izleme kodunu `solve` arayüzüne uyarlayıp kaba kuvvetle doğrulamak | Öğrenci kodu yazdı ve 50 rastgele örnekle doğrulama sonuçlarını inceledi |
| 2026-12-04 | 5. Top-Down DP | Kavram öğrenme / Kod inceleme | Antigravity (Gemini) | Belleklemeli DP, geri çıkarım ve özyineleme derinliği sınırını incelemek, öğrencinin yazdığı kodu `solve` arayüzüne uyarlayıp doğrulamak; elle deneme için `deneme.py` ve `test_calistir.bat` hazırlamak | Öğrenci kodu yazdı, doğrulama ve el testi düzenini inceledi |
| 2026-12-04 | 6. Bottom-Up DP | Kavram öğrenme / Kod inceleme | Antigravity (Gemini) | Tablolu DP ve geri çıkarımı incelemek, öğrencinin yazdığı kodu `solve` arayüzüne uyarlayıp kaba kuvvet ve Top-Down DP ile doğrulamak | Öğrenci kodu yazdı ve doğrulama sonuçlarını inceledi |
| 2026-12-04 | 7. Veri üretimi | Kod inceleme / Doğrulama | Antigravity (Gemini) | Öğrencinin yazdığı tekrarlanabilir veri üretecini aralık, dağılım ve tohum determinizmi açısından doğrulamak | Öğrenci kodu yazdı ve doğrulama sonuçlarını inceledi |
| 2026-12-04 | 8. Otomatik doğruluk testleri | Kod inceleme / Doğrulama | Antigravity (Gemini) | 102 rastgele örnek ve uç durum testlerini içeren `unittest` dosyasını inceleyip çalıştırmak | Öğrenci testleri yazdı ve `unittest` sonuçlarını doğruladı |
| 2026-12-04 | 9. Performans deneyleri | Kod inceleme / Deney yürütme | Antigravity (Gemini) | `metrics.py` ve `benchmark.py` kodlarını incelemek, deney matrisini çalıştırıp 630 ölçümü CSV çıktısında doğrulamak | Öğrenci kodları yazdı ve deney özetlerini inceledi |
| 2026-12-04 | 10. Grafikler ve analiz | Yardımcı betik tamamlama / Görsel doğrulama | Antigravity (Gemini) | `plot_results.py` içindeki kesik kalan grafik/tablo kısmını tamamlamak, 4 PNG grafiğini ve kuramsal oran tablolarını üretip görsel olarak kontrol etmek | Öğrenci grafik yapısını oluşturdu, üretilen grafikleri ve tabloları inceledi |
| 2026-12-04 | 11. Gerçek hayat uygulaması | Kod inceleme / Proje entegrasyonu | Antigravity (Gemini) | Öğrencinin 50 ürünlü `components.csv` verisini kontrol etmek ve `budget_selection.py` dosyasını projenin doğrulanmış `greedy`/`dp_bottom_up` ve `metrics` modülleriyle bütünleştirmek | Öğrenci gerçek verileri ve başlangıç betiğini hazırladı, entegre çıktıyı inceledi |
| 2026-12-04 | 12. Kuram ve rapor | Taslak düzenleme / Kuramsal derleme | Antigravity (Gemini) | `THEORY.md` kuramsal analizini ve öğrencinin deney, grafik, robotik uygulama verileriyle `report.md` taslağını derlemek | Öğrenci inceledi, kapak ve robotik uygulama ayrıntılarını doğruladı |
| 2026-12-12 | 12. Teslim ve canlı gösterim | PDF çıktısı / Gösterim aracı | Antigravity (Gemini) | `report.md` içine 5 sözde kodu ve iki veri türünün oran tablolarını eklemek, baskıya hazır PDF raporu, temiz kod ZIP paketi, `canli_demo.py`/`canli_demo.bat` ve canlı gösterim rehberini hazırlamak | Öğrenci canlı gösterim öncesi çıktıları inceledi |
| | | Kavram öğrenme | | | |
| | | Kod inceleme | | | |
| | | Hata ayıklama | | | |

<!-- TODO: Her yeni kullanım için bir satır ekle ve rapordaki kullanım beyanını bu kayıtla güncelle. -->

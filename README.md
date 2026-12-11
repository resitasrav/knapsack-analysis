# 0/1 Sırt Çantası Problemi

Bursa Teknik Üniversitesi Bilgisayar Mühendisliği Algoritma Analizi dersi için bireysel Python projesi. Kaba kuvvet, açgözlü seçim, budamalı geri izleme ve dinamik programlamanın iki sürümü aynı problem üzerinde karşılaştırılacak.

**Güncel durum** · Tüm aşamalar (1–12) tamamlandı: beş algoritma, veri üreteci, 102 örnekli otomatik doğruluk testleri, 630 ölçümlü deney verisi, 4 grafik, 50 ürünlü robotik uygulaması, kuramsal analiz (`docs/THEORY.md`), final raporu (`docs/report.md`) ve canlı bilgisayar gösterim aracı (`canli_demo.bat`) teslime hazır.

## Kurulum ve çalıştırma

Python 3.11 veya üzeri ve Git gerekir. Komutları `knapsack-analysis/` dizininden çalıştır.

### Windows PowerShell

Mevcut çalışma dizini uzun olduğu için sanal ortam yorumlayıcısına Windows'un uzun yol önekiyle eriş.

```powershell
python -m venv --without-pip .venv
$projectPython = '\\?\' + (Join-Path (Get-Location).Path '.venv\Scripts\python.exe')
& $projectPython -m ensurepip --upgrade --default-pip
& $projectPython -m pip install -r requirements.txt
& $projectPython main.py
& $projectPython -m unittest discover -v
```

Sanal ortam ve paketler hazırsa `$projectPython` değişkenini tanımlayıp ilgili çalıştırma komutunu kullan.

### Linux

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
python -m unittest discover -v
```

`main.py` proje durumunu gösterir. Test keşfinde algoritmalar tamamlanana kadar atlanan bir doğruluk testi şablonu görünür.

## Modüller

| Yol | Görev |
|---|---|
| `algorithms/` | Beş çözüm yaklaşımının ortak arayüzdeki şablonları |
| `models/` | Ortak `Item` ve `Result` veri modelleri |
| `utils/` | Rastgele veri üretimi, süre ölçümü ve yüzde sapma şablonları |
| `tests/` | Kaba kuvvet referanslı otomatik doğruluk testi şablonu |
| `experiments/` | CSV ölçümleri ve Matplotlib grafikleri için şablonlar |
| `application/` | Robotik komponent CSV başlığı ve bütçe karşılaştırması şablonu |
| `results/` | Ölçüm CSV dosyalarının ve grafiklerin konumu |
| `docs/` | İsterler, yol haritası, ilerleme, kuram, yapay zekâ kaydı ve rapor |

Her çözücü `solve(items: list[Item], capacity: int) -> Result` arayüzünü kullanır. `Result` çözüm adını, seçilen nesneleri ve ağırlık/değer toplamlarını taşır. Süre, deney sırasında çözücü çağrısının çevresinde ölçülecek.

## Proje belgeleri

- [Ödev isterleri](docs/REQUIREMENTS.md) ve [geliştirme yol haritası](docs/ROADMAP.md)
- [İlerleme kaydı](docs/PROGRESS.md) ve [kuramsal analiz taslağı](docs/THEORY.md)
- [Yapay zekâ kullanım kaydı](docs/AI_USAGE.md) ve [rapor şablonu](docs/report.md)

Bilgisayar başında canlı gösterim için `canli_demo.bat` dosyasını çalıştırabilirsin.

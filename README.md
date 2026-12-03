# 0/1 Sırt Çantası Problemi

Bursa Teknik Üniversitesi Bilgisayar Mühendisliği Algoritma Analizi dersi için bireysel Python projesi. Kaba kuvvet, açgözlü seçim, budamalı geri izleme ve dinamik programlamanın iki sürümü aynı problem üzerinde karşılaştırılacak.

**Güncel durum** · Aşamalar 1–6 tamamlandı: beş çözüm algoritmasının tamamı (`brute_force.py`, `greedy.py`, `backtracking.py`, `dp_top_down.py`, `dp_bottom_up.py`) uygulandı ve doğrulandı. Veri üretimi, otomatik doğruluk testleri, deneyler ve uygulama modülleri sırada.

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

Sıradaki geliştirme adımı `utils/data_generator.py` içinde ilişkisiz ve güçlü ilişkili veri üretimini uygulamak, ardından `tests/test_correctness.py` ile en az 100 örnekte otomatik doğruluk testlerini çalıştırmaktır.

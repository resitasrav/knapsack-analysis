# 0/1 Sırt Çantası Problemi: Kuramsal Analiz, Deneysel Karşılaştırma ve Robotik Satın Alma Uygulaması

## Kapak sayfası

**Bursa Teknik Üniversitesi · Mühendislik ve Doğa Bilimleri Fakültesi · Bilgisayar Mühendisliği Bölümü**

**BLM0334 · Algoritma Analizi ve Tasarımı · 2026–2027 Güz Yarıyılı**

| Alan | Bilgi |
|---|---|
| Öğrenci adı ve soyadı | Reşit Asrav |
| Öğrenci numarası | 23360859080 |
| Öğretim elemanı | Dr. Öğr. Gör. Seçkin Yılmaz |
| Teslim tarihi | 12 Aralık 2026 |
| Proje deposu | https://github.com/resitasrav/knapsack-analysis |

---

## İçindekiler

1. [Giriş](#1-giriş)
2. [Yöntem](#2-yöntem)
   - [2.1 Kuramsal Analiz](#21-kuramsal-analiz)
   - [2.2 Doğruluk Testleri ve Deney Düzeni](#22-doğruluk-testleri-ve-deney-düzeni)
   - [2.3 Gerçek Hayat Uygulaması: Robotik Komponent Satın Alma Optimizasyonu](#23-gerçek-hayat-uygulaması-robotik-komponent-satın-alma-optimizasyonu)
3. [Bulgular](#3-bulgular)
   - [3.1 Otomatik Doğruluk Testi Sonuçları](#31-otomatik-doğruluk-testi-sonuçları)
   - [3.2 Performans Ölçümleri ve Kuramsal Oran Analizi](#32-performans-ölçümleri-ve-kuramsal-oran-analizi)
   - [3.3 Gerçek Hayat Uygulaması Sonuçları](#33-gerçek-hayat-uygulaması-sonuçları)
4. [Sonuç ve Değerlendirme](#4-sonuç-ve-değerlendirme)
5. [Kaynakça ve Yapay Zekâ Kullanım Beyanı](#5-kaynakça-ve-yapay-zekâ-kullanım-beyanı)

---

## 1. Giriş

0/1 Sırt Çantası Problemi (*0/1 Knapsack Problem*), sınırlı bir kaynak kapasitesi $W$ altında her biri ağırlık $w_i$ ve değer $v_i$ taşıyan $n$ nesne arasından, toplam ağırlığı kapasiteyi aşmayacak biçimde en yüksek toplam değeri veren alt kümeyi seçmeyi amaçlayan klasik bir kombinatoryal optimizasyon problemidir. Nesneler bölünemediği ve her nesne en fazla bir kez seçilebildiği ($x_i \in \{0, 1\}$) için problem zayıf NP-zor (*weakly NP-hard*) sınıfındadır.

Bu çalışmada aynı problem üzerinde dört temel algoritma tasarım paradigması — **Kaba Kuvvet (Brute Force)**, **Açgözlü Seçim (Greedy)**, **Budamalı Geri İzleme (Backtracking / Branch & Bound)** ve **Dinamik Programlama** (hem **Yukarıdan Aşağı Belleklemeli / Top-Down Memoization** hem **Aşağıdan Yukarı Tablolu / Bottom-Up Tabulation** sürümleriyle toplam beş gerçekleme) — tek bir dilde (Python) ortak `solve(items, capacity) -> Result` arayüzüyle kodlanmış, doğrulanmış ve hem kuramsal hem deneysel olarak karşılaştırılmıştır. Ayrıca elde edilen çözücüler, *Sanayide Robotik Uygulamalar* yarışma takımının gerçek sponsorluk ve satın alma listesinden derlenen 50 robotik komponent üzerinde bütçe kısıtlı seçim problemine uygulanmıştır.

---

## 2. Yöntem

### 2.1 Kuramsal Analiz

Dört yaklaşımın ayrıntılı sözde kodları, biçimsel gerekçeleri ve ispat adımları [THEORY.md](THEORY.md) belgesinde verilmiştir. Aşağıda kuramsal çerçevenin özeti sunulmaktadır:

- **Problem modeli:** Pozitif tamsayı ağırlıklı ($w_i \in \mathbb{Z}^+$) ve değerli ($v_i \in \mathbb{Z}^+$) $n$ nesne ile $W \in \mathbb{Z}_{\ge 0}$ kapasitesi için amaç $\max \sum_{i=1}^n v_i x_i$, kısıtlar $\sum_{i=1}^n w_i x_i \le W$ ve $x_i \in \{0, 1\}$ şeklindedir.
- **Kaba Kuvvet (`algorithms/brute_force.py`):** $0 \dots 2^n - 1$ aralığındaki tüm bit maskelerini tarayarak her alt kümeyi değerlendirir. Zaman karmaşıklığı $\Theta(n \cdot 2^n)$, ek bellek $O(n)$'dir; tüm olasılıkları denediği için **kesin en iyi çözümü** garanti eder.
- **Açgözlü Seçim (`algorithms/greedy.py`):** Nesneleri $v_i / w_i$ oranına göre azalan sırada sıralar (`sorted`, orijinal listeyi bozmadan) ve sığanları tek geçişte çantaya ekler. Zaman $\Theta(n \log n)$, ek bellek $O(n)$'dir; ancak **en iyi çözümü garanti etmez**.
  - *Karşı örnek:* $W = 10$ için `(w=6, v=60, oran=10.0)`, `(w=5, v=45, oran=9.0)` ve `(w=5, v=45, oran=9.0)` girdisinde açgözlü yaklaşım ilk nesneyi seçip $60$ değerde kalır (4 birim boşluk oluşur); en iyi çözüm ise son iki nesneyi seçerek $90$ değere ulaşır (%33.33 sapma).
- **Budamalı Geri İzleme (`algorithms/backtracking.py`):** Önce nesneleri $v_i / w_i$ oranına göre sıralar, karar ağacında önce *al* sonra *alma* dallarına ilerler ve iki budama uygular:
  1. *Kapasite budaması:* `anlik_agirlik + w_i > W` ise *al* dalına hiç girilmez.
  2. *Kesirli sırt çantası üst sınır budaması:* Kesirli sırt çantasında ($x_i \in [0, 1]$) nesneler bölünebildiğinden $v_i / w_i$ oranına göre açgözlü doldurma değiş-tokuş argümanıyla kesin optimaldir. Kesirli problem 0/1 probleminin gevşetmesi olduğundan herhangi bir düğümdeki kesirli üst sınır $U$, o düğümden ulaşılabilir en iyi 0/1 değerinden daima büyüktür veya eşittir ($U \ge V^*$). $U \le \text{en\_iyi\_deger}$ ise dal güvenle kesilir. En kötü durum $O(n \cdot 2^n)$ zaman, $O(n)$ bellek ve **kesin en iyi garanti** sunar.
- **Dinamik Programlama (`dp_top_down.py` & `dp_bottom_up.py`):**
  - *Yineleme bağıntısı:* İlk $i$ nesne ve $w$ kapasitesi için:
    $$\text{dp}[i][w] = \begin{cases} \text{dp}[i-1][w], & w_i > w \\ \max(\text{dp}[i-1][w],\; v_i + \text{dp}[i-1][w - w_i]), & w_i \le w \end{cases}$$
    Taban durumlar $\text{dp}[0][w] = 0$ ve $\text{dp}[i][0] = 0$'dır.
  - *En iyi alt yapı (Optimal Substructure):* Optimal çözüm $S^*$, $i$. nesneyi içermiyorsa $(i-1, w)$ alt probleminin; içeriyorsa $S^* \setminus \{i\}$ kümesi $(i-1, w - w_i)$ alt probleminin optimal çözümü olmak zorundadır (kes-yapıştır / çelişki argümanı).
  - *Örtüşen alt problemler (Overlapping Subproblems):* Farklı seçim kombinasyonları aynı $(i, w)$ durumuna defalarca ulaştığından, her alt problemi bir kez hesaplayıp bellekte saklamak üstel tekrarı önler.
  - *Karmaşıklık ve sözde polinomluk:* Zaman ve seçim geri çıkarımı dâhil ek bellek $\Theta(nW)$'dir (Top-Down sürümde en fazla $O(nW)$ durum ziyaret edilir; Python'da $n = 1000$ için özyineleme sınırı `n + 100` olarak yükseltilmiştir). Kapasite $W$'yi temsil etmek için $b = \lfloor \log_2 W \rfloor + 1$ bit yeterli olduğundan $W \ge 2^{b-1}$ ve $\Theta(nW) = \Theta(n \cdot 2^b)$ olur. Dolayısıyla karmaşıklık girdi *değerine* göre polinom, girdi *bit uzunluğuna* göre üsteldir (**sözde polinom / pseudo-polynomial**).

| Yaklaşım | Zaman | Ek Bellek | Optimal Garanti |
|---|---|---|---|
| Kaba Kuvvet (`brute_force`) | $\Theta(n \cdot 2^n)$ | $O(n)$ | Var |
| Açgözlü (`greedy`) | $\Theta(n \log n)$ | $O(n)$ | Yok |
| Budamalı Geri İzleme (`backtracking`) | En kötü $O(n \cdot 2^n)$ | $O(n)$ | Var |
| DP Top-Down (`dp_top_down`) | $O(nW)$ | $O(nW)$ | Var |
| DP Bottom-Up (`dp_bottom_up`) | $\Theta(nW)$ | $\Theta(nW)$ | Var |

#### Dört Yaklaşımın (Beş Gerçeklemenin) Sözde Kodları

**1. Kaba Kuvvet (Bit Maskeleme):**
```text
ALGORİTMA KabaKuvvet(items, n, W)
    en_iyi_deger ← 0, en_iyi_agirlik ← 0, en_iyi_secim ← []
    İÇİN maske ← 0 .. (2^n - 1):
        anlik_agirlik ← 0, anlik_deger ← 0, anlik_secim ← []
        İÇİN i ← 0 .. (n - 1):
            EĞER (maske & (1 << i)) ≠ 0 İSE:
                anlik_agirlik ← anlik_agirlik + items[i].weight
                anlik_deger ← anlik_deger + items[i].value
                anlik_secim.ekle(items[i])
        EĞER anlik_agirlik ≤ W VE anlik_deger > en_iyi_deger İSE:
            en_iyi_deger ← anlik_deger, en_iyi_agirlik ← anlik_agirlik, en_iyi_secim ← anlik_secim
    DÖNDÜR (en_iyi_agirlik, en_iyi_deger, en_iyi_secim)
```

**2. Açgözlü Seçim (Greedy):**
```text
ALGORİTMA Acgozlu(items, n, W)
    sirali ← items listesini (v_i / w_i) oranına göre azalan sırala
    toplam_agirlik ← 0, toplam_deger ← 0, secim ← []
    İÇİN her nesne ∈ sirali:
        EĞER toplam_agirlik + nesne.weight ≤ W İSE:
            toplam_agirlik ← toplam_agirlik + nesne.weight
            toplam_deger ← toplam_deger + nesne.value
            secim.ekle(nesne)
    DÖNDÜR (toplam_agirlik, toplam_deger, secim)
```

**3. Budamalı Geri İzleme (Kapasite + Kesirli Üst Sınır):**
```text
ALGORİTMA UstSinir(sirali, n, W, index, anlik_agirlik, anlik_deger)
    toplam ← anlik_deger, kalan ← W - anlik_agirlik
    İÇİN i ← index .. (n - 1):
        EĞER sirali[i].weight ≤ kalan İSE:
            toplam ← toplam + sirali[i].value
            kalan ← kalan - sirali[i].weight
        DEĞİLSE:
            toplam ← toplam + (kalan * sirali[i].value) / sirali[i].weight
            KIR
    DÖNDÜR toplam

ALGORİTMA BudamaliGeriIzleme(items, n, W)
    sirali ← items listesini (v_i / w_i) oranına göre azalan sırala
    en_iyi_deger ← 0, en_iyi_agirlik ← 0, en_iyi_secim ← [], anlik_secim ← []
    YORDAM GeriIzle(index, anlik_agirlik, anlik_deger)
        EĞER anlik_deger > en_iyi_deger İSE:
            en_iyi_deger ← anlik_deger
            en_iyi_agirlik ← anlik_agirlik
            en_iyi_secim ← KOPYA(anlik_secim)
        EĞER index = n İSE DÖN
        EĞER UstSinir(sirali, n, W, index, anlik_agirlik, anlik_deger) ≤ en_iyi_deger İSE DÖN
        nesne ← sirali[index]
        EĞER anlik_agirlik + nesne.weight ≤ W İSE:        // Kapasite budaması
            anlik_secim.ekle(nesne)
            GeriIzle(index + 1, anlik_agirlik + nesne.weight, anlik_deger + nesne.value)
            anlik_secim.cikar()
        GeriIzle(index + 1, anlik_agirlik, anlik_deger)
    GeriIzle(0, 0, 0)
    DÖNDÜR (en_iyi_agirlik, en_iyi_deger, en_iyi_secim)
```

**4a. Dinamik Programlama — Yukarıdan Aşağı (Top-Down Memoization):**
```text
ALGORİTMA DP_TopDown(items, n, W)
    memo ← boş sözlük
    FONKSİYON f(i, kalan)
        EĞER i = n VEYA kalan = 0 İSE DÖNDÜR 0
        EĞER (i, kalan) ∈ memo İSE DÖNDÜR memo[(i, kalan)]
        alma ← f(i + 1, kalan)
        EĞER items[i].weight ≤ kalan İSE:
            sonuc ← max(alma, items[i].value + f(i + 1, kalan - items[i].weight))
        DEĞİLSE:
            sonuc ← alma
        memo[(i, kalan)] ← sonuc
        DÖNDÜR sonuc
    en_iyi_deger ← f(0, W)
    kalan ← W, toplam_agirlik ← 0, secim ← []
    İÇİN i ← 0 .. (n - 1):
        EĞER kalan = 0 İSE KIR
        EĞER f(i, kalan) ≠ f(i + 1, kalan) İSE:
            secim.ekle(items[i])
            toplam_agirlik ← toplam_agirlik + items[i].weight
            kalan ← kalan - items[i].weight
    DÖNDÜR (toplam_agirlik, en_iyi_deger, secim)
```

**4b. Dinamik Programlama — Aşağıdan Yukarı (Bottom-Up Tabulation):**
```text
ALGORİTMA DP_BottomUp(items, n, W)
    dp ← (n + 1) × (W + 1) boyutlu sıfır tablosu
    İÇİN i ← 1 .. n:
        nesne ← items[i - 1]
        İÇİN w ← 1 .. W:
            EĞER nesne.weight ≤ w İSE:
                dp[i][w] ← max(dp[i - 1][w], nesne.value + dp[i - 1][w - nesne.weight])
            DEĞİLSE:
                dp[i][w] ← dp[i - 1][w]
    w ← W, toplam_agirlik ← 0, secim ← []
    İÇİN i ← n'den 1'e geriye:
        EĞER dp[i][w] ≠ dp[i - 1][w] İSE:
            secim.ekle(items[i - 1])
            toplam_agirlik ← toplam_agirlik + items[i - 1].weight
            w ← w - items[i - 1].weight
    secim.ters_cevir()
    DÖNDÜR (toplam_agirlik, dp[n][W], secim)
```

---

### 2.2 Doğruluk Testleri ve Deney Düzeni

- **Yazılım ve donanım ortamı:** Windows 11 (64-bit), Intel 64-bit işlemci (16 mantıksal çekirdek), Python 3.14.5 sanal ortamı, Matplotlib 3.11.2. Hazır optimizasyon kütüphanesi kullanılmamıştır.
- **Veri üretimi (`utils/data_generator.py`):** Her deney koşulu ve tekrar için yerel `random.Random(seed)` üreteciyle tekrarlanabilir girdiler üretilmiştir:
  - *İlişkisiz (`uncorrelated`):* $w_i \in [1, 100]$, $v_i \in [1, 1000]$ bağımsız tamsayılar.
  - *Güçlü ilişkili (`strongly_correlated`):* $w_i \in [1, 100]$, $v_i = w_i + 10$.
- **Doğruluk testleri (`tests/test_correctness.py`):** Uç durumlar (`items=[]`, `W=0`, `W=-1`), karşı örnek, 50 ilişkisiz + 50 güçlü ilişkili ($1 \le n \le 15$) ve 2 adet $n = 20$ sınır örneği (toplam **102 rastgele örnek**) üzerinde `brute_force` referans alınarak kesin çözücülerin optimal eşitliği ve 5 algoritmanın tamamında kapasite ile 0/1 tekil seçim geçerliliği `unittest` ile sınanmıştır.
- **Performans deneyleri (`experiments/benchmark.py`):**
  - Çalışma süresi çözücü dışında `time.perf_counter_ns()` (`utils/metrics.py`) ile ölçülmüştür.
  - Her iki veri türünde ve her koşulda **5 tekrar** yapılmış, aynı tekrar içinde tüm uygun çözücülere **birebir aynı nesne listesi** verilerek tohum değeri (`2026 + sayaç`) CSV'ye kaydedilmiştir.
  - Deney matrisi:
    - *Küçük ölçek (5 algoritma):* `n = 10, 14, 16, 18, 20, 22`, `W = 500` (Kaba Kuvvet $n \le 25$ sınırında).
    - *Orta ölçek (4 algoritma):* `n = 30, 40, 50`, `W = 1000` (Geri İzleme $n \le 50$ sınırında).
    - *Büyük ölçek (Greedy + iki DP):* `(n, W) = (100, 1000), (250, 2500), (500, 5000), (1000, 10000)`.
    - *Sözde polinom kanıtı (Greedy + iki DP):* `n = 250` sabit, `W = 1000, 2500, 5000, 10000`.
  - Toplam **630 ölçüm** [benchmark_results.csv](../results/benchmark_results.csv) dosyasına kaydedilmiş, grafikler ve kuramsal oran tabloları `experiments/plot_results.py` ile üretilmiştir.

---

### 2.3 Gerçek Hayat Uygulaması: Robotik Komponent Satın Alma Optimizasyonu

*Sanayide Robotik Uygulamalar* yarışma takımının gerçek sponsorluk ve tedarik öncelik listesinden yola çıkılarak **50 farklı robotik komponent** (`application/components.csv`) modellenmiştir:

- **Veri seti kapsamı:** 26 adet MIKROE geliştirme/Click kartı + 24 adet ek robotik bileşen (SBC, LiDAR, DC motor, lineer aktüatör, motor sürücü, kamera, LiFePO4 batarya vb.) = **50 benzersiz 0/1 satın alma adayı** (katalog toplamı: `209.511 TL`). Sponsorluk listesindeki çoklu adetler tekil ürün fiyatına dönüştürülmüştür.
- **Fiyat kaynakları ve dönüşüm:**
  - *MIKROE ürünleri (26 adet):* 28 Kasım 2026 tarihli takım yönetim listesi USD birim fiyatları, 3 Aralık 2026 USD/TRY kapanış kuru (`50.8873`) ile TL'ye çevrilmiş ve en yakın tam TL'ye yuvarlanmıştır (ithalat vergisi ve kargo hariçtir).
  - *Ek ürünler (24 adet):* 4 Aralık 2026 tarihli mağaza araştırmasından (Robotistan, Pilli Batarya, Robolinkmarket) alınan perakende TL fiyatlarıdır.
- **Fayda puanı (`benefit_score`, 1–100):** Takım kaptanının yarışma görev gereksinimlerine dayalı öznel mühendislik değerlendirmesidir; görev kritikliği, performans katkısı, yeniden kullanım ve sistem entegrasyonu önemi birlikte değerlendirilmiştir (ölçülmüş alt puanların ağırlıklı toplamı değildir).
- **Matematiksel model ve kısıtlar:**
  $$\text{Maksimize et} \quad \sum_{i=1}^{50} \text{benefit}_i \cdot x_i \qquad \text{kısıt:} \quad \sum_{i=1}^{50} \text{price}_i \cdot x_i \le B, \quad x_i \in \{0, 1\}$$
  Ana bütçe $B = 127\,218\text{ TL}$ olarak belirlenmiş, ayrıca daha dar bir satın alma senaryosunu görmek amacıyla $B = 25\,000\text{ TL}$ bütçesinde de duyarlılık karşılaştırması yapılmıştır.
- **Model sınırları (şeffaflık notu):** Alternatif LiDAR/SBC modelleri arasında karşılıklı dışlama, parça uyumluluğu, zorunlu bileşen veya çoklu adet kısıtları modele eklenmemiştir; çıktı doğrudan eksiksiz bir forklift malzeme listesi (BOM) değil, bütçe kısıtlı aday seçimi olarak yorumlanmalıdır. Ayrıca `EXT-10–22` kayıtları fiyatı gösteren mağaza kategori sayfalarına işaret etmekte olup bazı ürünlerde araştırma anında stok dışı durumu görülmüştür.
- **Uygulama kodu (`application/budget_selection.py`):** Projenin doğrulanmış `algorithms.greedy` ve `algorithms.dp_bottom_up` çözücülerini doğrudan çalıştırarak aynı bütçede seçim, harcanan tutar, toplam fayda, süre ve yüzde sapmayı raporlar.

---

## 3. Bulgular

### 3.1 Otomatik Doğruluk Testi Sonuçları

`python -m unittest discover -v` çalıştırıldığında:

```text
test_against_brute_force (tests.test_correctness.TestCorrectness) ... ok
test_uc_durumlar_ve_karsi_ornek (tests.test_correctness.TestCorrectness) ... ok
----------------------------------------------------------------------
Ran 2 tests in 3.370s — OK
```

102 rastgele örneğin (`50 uncorrelated + 50 strongly_correlated + 2 n=20`) tamamında `backtracking`, `dp_top_down` ve `dp_bottom_up` çözücüleri `brute_force` ile **%100 aynı optimal değeri** üretmiş; tüm 5 algoritmada kapasite ve tekil seçim kısıtları eksiksiz sağlanmıştır. Benzer şekilde 630 satırlık performans deneyinde de tüm kesin çözücüler her satırda birebir aynı `optimal_value` değerini vermiştir.

---

### 3.2 Performans Ölçümleri ve Kuramsal Oran Analizi

#### İlişkisiz (Uncorrelated) ve Güçlü İlişkili (Strongly Correlated) Süre–`n` Grafikleri

![İlişkisiz Veri Süre-n Grafiği](../results/graphs/runtime_vs_n_uncorrelated.png)

![Güçlü İlişkili Veri Süre-n Grafiği](../results/graphs/runtime_vs_n_strongly_correlated.png)

İki dağılım arasındaki en çarpıcı fark **budamalı geri izleme (`backtracking`)** davranışındadır:
- `uncorrelated` veride değer/ağırlık oranları geniş bir aralıkta ayrıştığı için kesirli üst sınır budaması dalların büyük bölümünü anında keser ve `n = 50, W = 1000` iken ortalama süre yalnızca **0.191 ms** olur (DP Bottom-Up'tan ~34 kat hızlı).
- `strongly_correlated` veride ($v_i = w_i + 10$) oranlar birbirine çok yaklaştığından üst sınır gevşek kalır ve budama zayıflar; `n = 50, W = 1000` iken Backtracking **61.276 ms**'ye çıkarak (~320 kat yavaşlayarak) **DP Bottom-Up'ı (18.305 ms) geçer ve DP Top-Down'ı (58.329 ms) aşar.**

#### Sözde Polinom Davranış Kanıtı (`n = 250` Sabit, `W` Artıyor)

![Sözde Polinom Kanıtı n=250](../results/graphs/pseudo_polynomial_n250.png)

Nesne sayısı $n = 250$ sabit tutulup kapasite $W$, $1000$'den $10000$'e ($10\times$) çıkarıldığında:
- **Greedy** süresi kapasiteden tamamen bağımsız olarak `~0.05–0.10 ms` düzeyinde yatay kalır ($\Theta(n \log n)$).
- **DP Bottom-Up** süresi `uncorrelated` veride **36.28 ms → 420.13 ms** (`11.6×`), `strongly_correlated` veride **27.13 ms → 318.73 ms** (`11.7×`) artarak $W$ ile doğrusal ölçeklenmeyi doğrudan kanıtlar.
- **DP Top-Down**, aynı `(1000, 10000)` büyüklüğünde özyineleme ve `dict` hash tablosu maliyeti nedeniyle Bottom-Up'tan **~8 kat daha yavaş** çalışır (`14.38–19.12 s` vs `1.78–2.43 s`). *(Not: `uncorrelated` `n=250, W=1000` noktasında bir önceki `n=1000, W=10000` çalıştırmasından kalan ~10 milyon girdili `memo` sözlüğünün Python çöp toplayıcısı tarafından temizlenmesi nedeniyle tekil bir gecikme artışı gözlenmiştir.)*

#### Açgözlü (Greedy) Çözümün Yüzde Sapması

![Açgözlü Çözüm Yüzde Sapması](../results/graphs/greedy_deviation.png)

- `uncorrelated` veride ortalama sapma küçüktür (`%0.01` – `%1.95`; `n = 1000`'de `%0.010`).
- `strongly_correlated` veride nesnelerin oranları birbirine çok yakın olduğundan açgözlü kararların bıraktığı boşluk çok daha maliyetli olur ve sapma her boyutta `uncorrelated`'ın **4–10 katına** ulaşır (`n = 14`'te `%6.63`, `n = 22`'de `%5.32`, `n = 50`'de `%2.58`, `n = 1000`'de `%0.192`).

#### Kuramsal Fonksiyonlara Oran Tabloları (Özet)

Tam 630 ölçümlük oran tabloları [ratio_tables.md](../results/ratio_tables.md) dosyasındadır. Aşağıda hem **İlişkisiz (`uncorrelated`)** hem **Güçlü İlişkili (`strongly_correlated`)** veri türleri için temel boyutlardaki oranlar özetlenmiştir (5 tekrar ortalaması):

| Veri Türü | Algoritma | Kuramsal $f(n,W)$ | `(n, W)` | Ort. Süre (ms) | $f(n,W)$ | Süre (ns) / $f(n,W)$ |
|---|---|---|---|---:|---:|---:|
| `uncorrelated` | **Brute Force** | $2^n$ | `(10, 500)` | 0.9395 | 1,024 | 917.52 |
| `uncorrelated` | **Brute Force** | $2^n$ | `(16, 500)` | 86.5507 | 65,536 | 1,320.66 |
| `uncorrelated` | **Brute Force** | $2^n$ | `(20, 500)` | 2,090.7321 | 1,048,576 | 1,993.88 |
| `uncorrelated` | **Brute Force** | $2^n$ | `(22, 500)` | 8,278.0424 | 4,194,304 | 1,973.64 |
| `uncorrelated` | **Greedy** | $n \log_2 n$ | `(100, 1000)` | 0.0873 | 664.4 | 131.43 |
| `uncorrelated` | **Greedy** | $n \log_2 n$ | `(250, 2500)` | 0.0967 | 1,991.4 | 48.57 |
| `uncorrelated` | **Greedy** | $n \log_2 n$ | `(500, 5000)` | 0.1679 | 4,482.9 | 37.45 |
| `uncorrelated` | **Greedy** | $n \log_2 n$ | `(1000, 10000)` | 0.9016 | 9,965.8 | 90.47 |
| `uncorrelated` | **DP Bottom-Up** | $nW$ | `(100, 1000)` | 14.4094 | 100,000 | 144.09 |
| `uncorrelated` | **DP Bottom-Up** | $nW$ | `(250, 2500)` | 117.7091 | 625,000 | 188.33 |
| `uncorrelated` | **DP Bottom-Up** | $nW$ | `(500, 5000)` | 446.9037 | 2,500,000 | 178.76 |
| `uncorrelated` | **DP Bottom-Up** | $nW$ | `(1000, 10000)` | 1,781.0670 | 10,000,000 | 178.11 |
| `uncorrelated` | **DP Top-Down** | $nW$ | `(100, 1000)` | 62.6010 | 100,000 | 626.01 |
| `uncorrelated` | **DP Top-Down** | $nW$ | `(250, 2500)` | 600.8843 | 625,000 | 961.41 |
| `uncorrelated` | **DP Top-Down** | $nW$ | `(500, 5000)` | 3,027.7104 | 2,500,000 | 1,211.08 |
| `uncorrelated` | **DP Top-Down** | $nW$ | `(1000, 10000)` | 14,382.5369 | 10,000,000 | 1,438.25 |
| `strongly_correlated` | **Brute Force** | $2^n$ | `(10, 500)` | 0.7460 | 1,024 | 728.55 |
| `strongly_correlated` | **Brute Force** | $2^n$ | `(16, 500)` | 79.1900 | 65,536 | 1,208.34 |
| `strongly_correlated` | **Brute Force** | $2^n$ | `(20, 500)` | 1,737.5557 | 1,048,576 | 1,657.06 |
| `strongly_correlated` | **Brute Force** | $2^n$ | `(22, 500)` | 11,621.5654 | 4,194,304 | 2,770.80 |
| `strongly_correlated` | **Greedy** | $n \log_2 n$ | `(100, 1000)` | 0.0609 | 664.4 | 91.72 |
| `strongly_correlated` | **Greedy** | $n \log_2 n$ | `(250, 2500)` | 0.1995 | 1,991.4 | 100.20 |
| `strongly_correlated` | **Greedy** | $n \log_2 n$ | `(500, 5000)` | 0.5156 | 4,482.9 | 115.02 |
| `strongly_correlated` | **Greedy** | $n \log_2 n$ | `(1000, 10000)` | 0.4288 | 9,965.8 | 43.02 |
| `strongly_correlated` | **DP Bottom-Up** | $nW$ | `(100, 1000)` | 37.6743 | 100,000 | 376.74 |
| `strongly_correlated` | **DP Bottom-Up** | $nW$ | `(250, 2500)` | 241.7509 | 625,000 | 386.80 |
| `strongly_correlated` | **DP Bottom-Up** | $nW$ | `(500, 5000)` | 1,193.8961 | 2,500,000 | 477.56 |
| `strongly_correlated` | **DP Bottom-Up** | $nW$ | `(1000, 10000)` | 2,425.4540 | 10,000,000 | 242.55 |
| `strongly_correlated` | **DP Top-Down** | $nW$ | `(100, 1000)` | 122.4623 | 100,000 | 1,224.62 |
| `strongly_correlated` | **DP Top-Down** | $nW$ | `(250, 2500)` | 1,296.2226 | 625,000 | 2,073.96 |
| `strongly_correlated` | **DP Top-Down** | $nW$ | `(500, 5000)` | 6,386.0007 | 2,500,000 | 2,554.40 |
| `strongly_correlated` | **DP Top-Down** | $nW$ | `(1000, 10000)` | 19,124.3628 | 10,000,000 | 1,912.44 |

**Tablo yorumu:**
- **DP Bottom-Up** için $nW$ çarpımı `100.000`'den `10.000.000`'a (**100 kat**) büyüdüğü halde `Süre (ns) / (nW)` oranı **144–188 ns** dar bandında sabit kalmıştır — bu, $\Theta(nW)$ kuramsal karmaşıklığının güçlü bir deneysel doğrulamasıdır.
- **Brute Force** için `Süre (ns) / 2^n` oranının $n=10$'da `918`'den $n=22$'de `1974`'e (~2.15 kat) çıkması, bit maskeleme gerçeklemesindeki iç `n` döngüsü nedeniyle gerçek karmaşıklığın $\Theta(n \cdot 2^n)$ olmasıyla (`22/10 = 2.2`) birebir örtüşmektedir!

---

### 3.3 Gerçek Hayat Uygulaması Sonuçları

50 robotik komponent (`209.511 TL` katalog toplamı) üzerinde `python -m application.budget_selection` çalıştırıldığında elde edilen karşılaştırma:

| Bütçe ($B$) | Yaklaşım | Seçilen Ürün | Harcanan (TL) | Kalan Bütçe (TL) | Toplam Fayda | Süre (ms) | Sapma / Kazanç |
|---|---|---:|---:|---:|---:|---:|---|
| **`127.218 TL`** *(Ana)* | Greedy | 47 | 115,507 | 11,711 | 3,453 | 0.017 | %0.72 sapma |
| **`127.218 TL`** *(Ana)* | **DP Bottom-Up** | 47 | 127,110 | **108** | **3,478** | 756.631 | **+25 fayda puanı** |
| **`25.000 TL`** *(Dar)* | Greedy | 29 | 23,842 | 1,158 | 2,084 | 0.015 | %1.51 sapma |
| **`25.000 TL`** *(Dar)* | **DP Bottom-Up** | 29 | 24,931 | **69** | **2,116** | 135.505 | **+32 fayda puanı** |

- **Ana bütçe (`127.218 TL`) incelemesi:** Açgözlü algoritma fayda/fiyat oranı yüksek küçük modülleri sırayla aldıktan sonra `MIKROE-5803` (`2.086 TL`, fayda `45`) parçasını seçmiş ve bütçede `11.711 TL` kullanılmayan boşluk bırakmıştır. DP Bottom-Up ise `MIKROE-5803`'ü dışarıda bırakıp boşluğu değerlendirerek `MIKROE-5441: Mikromedia HMI 7 Capacitive` (`13.689 TL`, fayda `70`) ekranını seçmiş, kalan bütçeyi `108 TL`'ye indirmiş ve net **+25 fayda puanı** kazandırmıştır. Her iki çözümde de çok yüksek maliyetli `EXT-02` (`54.159 TL`) ve `EXT-05` (`26.156 TL`) bütçe dışında kalmıştır.
- **Dar bütçe (`25.000 TL`) incelemesi:** Bütçe daraldıkça Greedy'nin sapması `%0.72`'den **`%1.51`**'e yükselmiş; DP, `MIKROE-4922` (`896 TL`, fayda `43`) yerine `MIKROE-6601: Ultrasonic 4 Click` (`1.985 TL`, fayda `75`) seçerek **+32 puan** avantaj sağlamıştır.

---

## 4. Sonuç ve Değerlendirme

1. **Kaba kuvvet hangi `n` değerinden sonra kullanılamaz hale gelir?**  
   Deneylerimizde Python ortamında Kaba Kuvvet `n = 18`'de `~0.35 s`, `n = 20`'de `~2 s`, `n = 22`'de **`8.3–11.6 s`** sürmüştür. Her `+1` nesne süreyi iki katından fazla büyüttüğünden `n = 25` yaklaşık `1–1.5 dakika`, `n = 30` yaklaşık `30–45 dakika`, `n = 40` ise **yıllar** mertebesine ulaşır. Programlama dilini C gibi derlenen bir dile değiştirmek yalnızca sabit çarpanı (~30–100×) küçültür; ancak üstel büyüme $2^n$ değişmediği için kullanılabilirlik sınırını yalnızca 5–7 nesne ileri öteleyebilir (`n ≈ 28–30`).
2. **Üstel ve sözde polinom davranışın somut karşılaştırması:**  
   Kaba Kuvvet yalnızca `n = 22` nesnede `~10 saniye` harcarken, DP Bottom-Up **45 kat daha fazla nesne (`n = 1000, W = 10000`)** içeren girdiyi yalnızca **`1.78–2.43 saniyede`** kesin olarak çözmüştür. Buna karşın DP'nin zayıf noktası $W$ kapasitesinin büyüklüğüdür: `n = 250` sabitken `W` 10 kat artınca DP süresi ~11.6 kat artmış, robotik uygulamada da `n = 50` gibi küçük bir nesne sayısına rağmen `W = 127.218` olduğu için DP `0.76 s` sürmüştür. Kapasite $W$ milyonlar veya milyarlar mertebesinde olduğunda DP tablosu hem süre hem RAM açısından tıkanır.
3. **Açgözlü çözüm ne zaman tercih edilmelidir?**  
   Açgözlü yaklaşım `n = 1000`'de bile **1 milisaniyenin altında** çalışmış ve ilişkisiz verilerde en iyi çözüme `%99`–`%99.99` oranında yaklaşmıştır. Gerçek zamanlı milisaniye kısıtı bulunan sistemlerde, kapasite $W$'nin çok büyük olup DP'nin bellek/süre sınırlarını aştığı durumlarda ve küçük bir değer kaybının kabul edilebilir olduğu problemlerde açgözlü çözüm mantıklıdır. Ancak bütçenin yüksek maliyetli parçalar içerdiği robotik satın alma gibi kararlarda veya güçlü ilişkili (`strongly_correlated`) problemlerde DP Bottom-Up saniyenin altında kesin optimal sonucu vererek açıkça üstünlük sağlar.

---

## 5. Kaynakça ve Yapay Zekâ Kullanım Beyanı

### Akademik Kaynaklar
1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press.
2. Kellerer, H., Pferschy, U., & Pisinger, D. (2004). *Knapsack Problems*. Springer.
3. Martello, S., & Toth, P. (1990). *Knapsack Problems: Algorithms and Computer Implementations*. John Wiley & Sons.

### Robotik Uygulama Fiyat Kaynakları
4. MIKROE Yönetim Fiyat Listesi (28 Kasım 2026): https://docs.google.com/spreadsheets/d/1EPpK47k3ILW6g_-Ymkq3It-BYQo0laU8/edit
5. Investing.com USD/TRY Geçmiş Verileri (3 Aralık 2026 kapanış kuru `50.8873`): https://www.investing.com/currencies/usd-try-historical-data
6. Robotistan (4 Aralık 2026 araştırma fiyatları): https://www.robotistan.com/
7. Pilli Batarya (4 Aralık 2026 araştırma fiyatı): https://www.pillibatarya.com.tr/24-volt-30-amper-lifepo4-batarya
8. Robolinkmarket (4 Aralık 2026 araştırma fiyatı): https://www.robolinkmarket.com/gy-vl53l0xv2-lazer-mesafe-olcme-sensoru-940nm
9. Tüm 50 ürünün tekil URL ve tarih kayıtları: [application/components.csv](../application/components.csv)

### Yapay Zekâ Kullanım Beyanı
Bu çalışmada yapay zekâ araçları, ayrıntılı günlüğü [AI_USAGE.md](AI_USAGE.md) dosyasında tutulduğu üzere yalnızca altyapı oluşturma, kavram öğrenme, kod inceleme, doğrulama ve rapor taslağı düzenleme desteği amacıyla kullanılmıştır:
- **OpenAI Codex (2026-11-27):** Ödev yönergesinin incelenmesi, proje dizin yapısının, ortak `Item`/`Result` modellerinin ve boş modül şablonlarının oluşturulması.
- **Antigravity / Gemini (2026-12-04 & 2026-12-12):** Beş algoritma ve veri/deney modüllerinin öğrenci tarafından anlaşılıp uygulanması sürecinde kavram rehberliği, kod inceleme, doğrulama testlerinin çalıştırılması, `plot_results.py` yardımcı betiğinin tamamlanması, `budget_selection.py`'nin proje çözücülerine entegre edilmesi, kuramsal/rapor taslaklarının derlenmesi, PDF çıktı üretimi ve canlı gösterim aracının hazırlanması.

Tüm algoritma mantıkları, deneysel bulgular, robotik veri seçimi ve nihai değerlendirmeler öğrenci tarafından incelenmiş ve doğrulanmıştır.

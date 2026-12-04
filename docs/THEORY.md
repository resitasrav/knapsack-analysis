# Kuramsal Analiz

## 0/1 sırt çantası probleminin tanımı ve gösterimler

0/1 sırt çantası problemi (*0/1 Knapsack Problem*), sınırlı bir kapasite altında toplam değeri enbüyütmeye çalışan temel bir kombinatoryal optimizasyon problemidir.

- **Nesne sayısı:** $n \in \mathbb{Z}_{\ge 0}$
- **Nesneler:** Her $i \in \{1, 2, \dots, n\}$ için pozitif tamsayı ağırlık $w_i \in \mathbb{Z}^+$ ve pozitif tamsayı değer $v_i \in \mathbb{Z}^+$
- **Çanta kapasitesi:** Negatif olmayan tamsayı $W \in \mathbb{Z}_{\ge 0}$
- **Karar değişkenleri:** Her nesne için $x_i \in \{0, 1\}$ ($x_i = 1$: nesne seçilir; $x_i = 0$: nesne seçilmez). Nesneler bölünemez ve her nesne en fazla bir kez alınabilir.

Matematiksel model:

$$\text{Maksimize et} \quad Z = \sum_{i=1}^{n} v_i x_i$$

$$\text{Kısıtlar:} \quad \sum_{i=1}^{n} w_i x_i \le W, \qquad x_i \in \{0, 1\} \quad \forall i \in \{1, \dots, n\}$$

---

## Kaba kuvvet (Brute Force)

### Sözde kod

Projede uygulanan bit maskeleme tabanlı kaba kuvvet yaklaşımı, $0$'dan $2^n - 1$'e kadar tüm $n$-bitlik seçim vektörlerini tarar:

```text
ALGORİTMA KabaKuvvet(items, n, W)
    en_iyi_deger ← 0
    en_iyi_agirlik ← 0
    en_iyi_secim ← []

    İÇİN maske ← 0 .. (2^n - 1):
        anlik_agirlik ← 0
        anlik_deger ← 0
        anlik_secim ← []

        İÇİN i ← 0 .. (n - 1):
            EĞER (maske & (1 << i)) ≠ 0 İSE:
                anlik_agirlik ← anlik_agirlik + items[i].weight
                anlik_deger ← anlik_deger + items[i].value
                anlik_secim.ekle(items[i])

        EĞER anlik_agirlik ≤ W VE anlik_deger > en_iyi_deger İSE:
            en_iyi_deger ← anlik_deger
            en_iyi_agirlik ← anlik_agirlik
            en_iyi_secim ← anlik_secim

    DÖNDÜR (en_iyi_agirlik, en_iyi_deger, en_iyi_secim)
```

### Zaman karmaşıklığı ve ek bellek gereksinimi

- **Zaman karmaşıklığı:** $\Theta(n \cdot 2^n)$. Toplam $2^n$ alt küme üretilir ve her alt küme için iç döngüde $n$ bit kontrol edilerek ağırlık ve değer toplamı hesaplanır. (Özyinelemeli kaba kuvvet tasarımında düğüm sayısı $\Theta(2^n)$, en iyi alt kümenin kopyalanması dâhil en kötü durum $O(n \cdot 2^n)$ olur.)
- **Ek bellek gereksinimi:** $O(n)$. Yalnızca o an değerlendirilen alt küme (`anlik_secim`) ve şimdiye kadar bulunan en iyi alt küme (`en_iyi_secim`) en fazla $n$ nesne tutar.

### En iyi çözüm garantisi

**Evet (kesin / optimal).** Geçerli tüm alt kümelerin tamamı eksiksiz olarak değerlendirildiği için bulunan çözümün global en iyi değer olduğu kesindir. Bu nedenle projedeki otomatik doğruluk testlerinde referans çözücü olarak kullanılmıştır.

---

## Açgözlü seçim (Greedy)

### Sözde kod

```text
ALGORİTMA Acgozlu(items, n, W)
    sirali ← items listesini (v_i / w_i) oranına göre azalan sırala (orijinali bozmadan)
    toplam_agirlik ← 0
    toplam_deger ← 0
    secim ← []

    İÇİN her nesne ∈ sirali:
        EĞER toplam_agirlik + nesne.weight ≤ W İSE:
            toplam_agirlik ← toplam_agirlik + nesne.weight
            toplam_deger ← toplam_deger + nesne.value
            secim.ekle(nesne)

    DÖNDÜR (toplam_agirlik, toplam_deger, secim)
```

### Zaman karmaşıklığı ve ek bellek gereksinimi

- **Zaman karmaşıklığı:** $\Theta(n \log n)$. Nesnelerin değer/ağırlık oranına göre sıralanması $\Theta(n \log n)$ (Python Timsort: en kötü durum $O(n \log n)$), ardından sıralı liste üzerinde yapılan tek geçişli tarama $\Theta(n)$ sürer. Baskın terim $\Theta(n \log n)$'dir.
- **Ek bellek gereksinimi:** $O(n)$. Orijinal listeyi korumak için oluşturulan sıralı kopya ve seçilen nesneler listesi en fazla $n$ eleman tutar.

### En iyi çözüm garantisi

**Hayır.** 0/1 sırt çantasında açgözlü yaklaşım her zaman en iyi çözümü bulmaz; yalnızca çok hızlı bir sezgisel (yaklaşık) çözümdür.

### 0/1 sırt çantasında karşı örnek

Kapasite $W = 10$ ve üç nesne olsun:

| Nesne | Ağırlık ($w_i$) | Değer ($v_i$) | Oran ($v_i / w_i$) |
|---|---:|---:|---:|
| Nesne 1 | 6 | 60 | **10.0** |
| Nesne 2 | 5 | 45 | 9.0 |
| Nesne 3 | 5 | 45 | 9.0 |

- **Açgözlü çözüm:** En yüksek orana sahip Nesne 1'i (`w=6, v=60`) seçer. Kalan kapasite $10 - 6 = 4$ olur; ne Nesne 2 (`w=5`) ne de Nesne 3 (`w=5`) kalan alana sığar. Toplam değer **60** olarak kalır ve çantanın 4 birimlik kapasitesi boşa gider.
- **En iyi (optimal) çözüm:** Nesne 2 ve Nesne 3 birlikte seçilir (`w = 5 + 5 = 10 ≤ 10`), toplam değer **90** olur.
- **Sonuç:** Açgözlü seçim, nesneler bölünemediği için yerel olarak en kârlı parçayı seçerek daha verimli bir kombinasyonu engellemiş ve en iyi çözümden $\frac{90 - 60}{90} \times 100 = \%33.33$ oranında sapmıştır.

---

## Budamalı geri izleme (Backtracking / Branch & Bound)

### Sözde kod

```text
ALGORİTMA UstSinir(sirali, n, W, index, anlik_agirlik, anlik_deger)
    toplam ← anlik_deger
    kalan ← W - anlik_agirlik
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

        EĞER UstSinir(sirali, n, W, index, anlik_agirlik, anlik_deger) ≤ en_iyi_deger İSE:
            DÖN   // Üst sınır budaması

        nesne ← sirali[index]
        // Dal 1: Nesneyi AL (Kapasite budaması ile)
        EĞER anlik_agirlik + nesne.weight ≤ W İSE:
            anlik_secim.ekle(nesne)
            GeriIzle(index + 1, anlik_agirlik + nesne.weight, anlik_deger + nesne.value)
            anlik_secim.cikar()

        // Dal 2: Nesneyi ALMA
        GeriIzle(index + 1, anlik_agirlik, anlik_deger)

    GeriIzle(0, 0, 0)
    DÖNDÜR (en_iyi_agirlik, en_iyi_deger, en_iyi_secim)
```

### Zaman karmaşıklığı ve ek bellek gereksinimi

- **Zaman karmaşıklığı:** En kötü durumda $O(2^n)$ (daha kesin olarak her düğümde üst sınır hesabı $O(n)$ sürebildiği için $O(n \cdot 2^n)$). Budama hiçbir dalı kesemezse karar ağacının tamamı gezilir. Ancak pratikte, özellikle değer/ağırlık oranlarının ayrıştığı ilişkisiz (*uncorrelated*) verilerde arama ağacının büyük bölümü budandığı için kaba kuvvete kıyasla çok daha hızlıdır.
- **Ek bellek gereksinimi:** $O(n)$. Sıralı nesne listesi, anlık/en iyi seçim listeleri ve en fazla $n$ derinliğindeki özyineleme çağrı yığını doğrusal bellek kullanır.

### En iyi çözüm garantisi

**Evet (kesin / optimal).** Yalnızca kapasiteyi aşan geçersiz dallar ile daha yüksek değer üretemeyeceği matematiksel olarak ispatlanan dallar budandığı için optimal çözüm asla elenmez.

### Kapasite budaması

`anlik_agirlik + nesne.weight > W` olduğunda nesneyi alma dalına hiç girilmez. Kaba kuvvetin aksine, geçersiz olduğu baştan belli olan bir ön-ekin altındaki tüm $2^{n - \text{index} - 1}$ alt dal tek seferde elenmiş olur.

### Kesirli sırt çantasında açgözlü seçimin garantisi ve üst sınır ilişkisi

1. **Kesirli sırt çantasında açgözlü seçimin kesinliği:** Kesirli sırt çantasında ($x_i \in [0, 1]$) nesneler istenen oranda bölünebilir. Çantanın her bir birim kapasitesini en yüksek birim değere ($v_i / w_i$) sahip nesneyle doldurmak en iyidir. Değiş-tokuş (*exchange*) argümanıyla, en yüksek oranlı nesneden daha az alıp daha düşük oranlı bir nesneden ağırlık ekleyen herhangi bir çözümde, düşük oranlı ağırlıktan $\varepsilon$ kadar çıkarıp yüksek oranlı nesneden $\varepsilon$ kadar eklemek kapasiteyi korurken toplam değeri kesinlikle artırır (veya eşit tutar). Dolayısıyla azalan $v_i / w_i$ sırasıyla açgözlü seçim kesirli sırt çantasında **kesin optimaldir**.
2. **Üst sınır ilişkisi:** Kesirli sırt çantası, 0/1 sırt çantasının kısıtlarının gevşetilmesidir ($\{0, 1\} \subset [0, 1]$). Bu nedenle karar ağacındaki herhangi bir `(index, anlik_agirlik, anlik_deger)` düğümünden itibaren kalan nesnelerle elde edilebilecek en iyi 0/1 değeri $V^*$, aynı düğümden kesirli sırt çantasıyla elde edilen üst sınır $U$'yu asla aşamaz:
   $$V^* \le U$$
   Dolayısıyla $U \le \text{en\_iyi\_deger}$ koşulu sağlandığında $V^* \le \text{en\_iyi\_deger}$ olduğu kesindir; bu daldan mevcut en iyi çözümden daha yüksek bir değer çıkması imkânsızdır ve dal güvenle budanır. Ayrıca önce yüksek oranlı nesneleri **al** dalıyla denemek, `en_iyi_deger` eşiğinin erken yükselmesini sağlayarak budamayı hızlandırır.

---

## Dinamik programlama (Dynamic Programming)

### Alt problem ve yineleme bağıntısı

İlk $i$ nesne $\{1, \dots, i\}$ ve $w \in \{0, \dots, W\}$ kapasitesi kullanılarak elde edilebilecek en büyük toplam değer $\text{dp}[i][w]$ ile tanımlanır.

- **Taban durumlar:**
  $$\text{dp}[0][w] = 0 \quad (0 \le w \le W), \qquad \text{dp}[i][0] = 0 \quad (0 \le i \le n)$$
- **Yineleme bağıntısı ($1 \le i \le n,\; 1 \le w \le W$):**
  $$\text{dp}[i][w] = \begin{cases} \text{dp}[i - 1][w], & w_i > w \\[4pt] \max\!\bigl(\text{dp}[i - 1][w],\; v_i + \text{dp}[i - 1][w - w_i]\bigr), & w_i \le w \end{cases}$$

*(Yukarıdan aşağı belleklemeli sürümde eşdeğer olarak $f(i, k)$, $i$. nesneden sona kadar kalan $k$ kapasiteyle ulaşılabilen en büyük değeri temsil eder.)*

### En iyi alt yapı (Optimal Substructure)

İlk $i$ nesne ve $w$ kapasiteli problemin optimal bir çözümü $S^*$ olsun:
- **Durum 1 ($i \notin S^*$):** $S^*$, yalnızca ilk $i - 1$ nesneyi kullanır ve ağırlığı $\le w$'dir. Eğer ilk $i - 1$ nesne ve $w$ kapasitesi için $S^*$'dan daha yüksek değerli bir $S'$ çözümü olsaydı, $S'$ aynı zamanda ilk $i$ nesne için de geçerli olup $S^*$'dan daha iyi olurdu (çelişki). Demek ki $S^*$, $(i - 1, w)$ alt probleminin optimal çözümüdür.
- **Durum 2 ($i \in S^*$):** $S^* \setminus \{i\}$ kümesinin ağırlığı $\le w - w_i$'dir. Eğer ilk $i - 1$ nesne ve $w - w_i$ kapasitesi için daha yüksek değerli bir $S'$ olsaydı, $S' \cup \{i\}$ geçerli olup $S^*$'dan daha yüksek değer verirdi (çelişki). Demek ki $S^* \setminus \{i\}$, $(i - 1, w - w_i)$ alt probleminin optimal çözümüdür.

Bu iki durum, problemin en iyi alt yapı özelliğini sağladığını ve yukarıdaki yineleme bağıntısının doğruluğunu kanıtlar.

### Örtüşen alt problemler (Overlapping Subproblems)

Saf özyinelemeli karar ağacında farklı nesne kombinasyonları aynı toplam ağırlığı harcadığında aynı `(i, kalan)` alt problemine defalarca ulaşılır. Örneğin ağırlıkları toplamı $10$ olan $\{1, 2\}$ ve $\{3\}$ seçimleri, kalan nesneler için birebir aynı alt problemi üretir. Toplamda en fazla $(n + 1)(W + 1)$ benzersiz durum varken, saf özyineleme $2^n$ çağrı yapabilir. Dinamik programlama her alt problemi yalnızca bir kez çözüp bellekte saklayarak üstel tekrarı ortadan kaldırır.

### Top-Down Memoization sözde kodu

```text
ALGORİTMA DP_TopDown(items, n, W)
    memo ← boş sözlük

    FONKSİYON f(i, kalan)
        EĞER i = n VEYA kalan = 0 İSE DÖNDÜR 0
        EĞER (i, kalan) ∈ memo İSE DÖNDÜR memo[(i, kalan)]

        alma ← f(i + 1, kalan)
        EĞER items[i].weight ≤ kalan İSE:
            al ← items[i].value + f(i + 1, kalan - items[i].weight)
            sonuc ← max(alma, al)
        DEĞİLSE:
            sonuc ← alma

        memo[(i, kalan)] ← sonuc
        DÖNDÜR sonuc

    en_iyi_deger ← f(0, W)

    // Seçilen nesnelerin geri çıkarımı
    kalan ← W, toplam_agirlik ← 0, secim ← []
    İÇİN i ← 0 .. (n - 1):
        EĞER kalan = 0 İSE KIR
        EĞER f(i, kalan) ≠ f(i + 1, kalan) İSE:
            secim.ekle(items[i])
            toplam_agirlik ← toplam_agirlik + items[i].weight
            kalan ← kalan - items[i].weight

    DÖNDÜR (toplam_agirlik, en_iyi_deger, secim)
```

*(Uygulama notu: Büyük $n$ değerlerinde, örneğin $n = 1000$, özyineleme derinliği Python'ın varsayılan `1000` sınırına yaklaştığından çalışma öncesinde güvenli sınır olarak `n + 100` ayarlanmıştır.)*

### Bottom-Up Tabulation sözde kodu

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

    // Seçilen nesnelerin tablodan geri çıkarımı
    w ← W, toplam_agirlik ← 0, secim ← []
    İÇİN i ← n'den 1'e geriye:
        EĞER dp[i][w] ≠ dp[i - 1][w] İSE:
            nesne ← items[i - 1]
            secim.ekle(nesne)
            toplam_agirlik ← toplam_agirlik + nesne.weight
            w ← w - nesne.weight
    secim.ters_cevir()

    DÖNDÜR (toplam_agirlik, dp[n][W], secim)
```

### Zaman karmaşıklığı ve ek bellek gereksinimi

- **Bottom-Up (Tabulation):**
  - **Zaman:** $\Theta(nW)$. $(n + 1) \times (W + 1)$ tablosundaki $n \cdot W$ hücrenin her biri $O(1)$ işlemle doldurulur; geri çıkarım $O(n)$ sürer.
  - **Ek bellek:** $\Theta(nW)$. Seçilen nesneleri geri çıkarabilmek için tüm 2B tablo bellekte tutulur. *(Yalnızca en iyi sayısal değer istenseydi tek boyutlu diziyle $O(W)$ belleğe indirilebilirdi.)*
- **Top-Down (Memoization):**
  - **Zaman:** $O(nW)$ (en kötü durumda $\Theta(nW)$). En fazla $n \cdot W$ benzersiz `(i, kalan)` durumu hesaplanır ve her biri amortize $O(1)$ sözlük erişimiyle saklanır. Pratikte özyineleme ve hash tablosu sabit yükü nedeniyle Bottom-Up'tan daha yavaş çalışabilir.
  - **Ek bellek:** $O(nW)$ (`memo` sözlüğü + $O(n)$ çağrı yığını).

### En iyi çözüm garantisi

**Evet (kesin / optimal).** En iyi alt yapı özelliği ve tüm gerekli alt problemlerin eksiksiz değerlendirilmesi sayesinde hem Top-Down hem Bottom-Up sürüm kesin en iyi çözümü üretir.

### Sözde polinom zaman (Pseudo-Polynomial Time)

Dinamik programlamanın $\Theta(nW)$ karmaşıklığı ilk bakışta $n$ ve $W$ değişkenlerinde polinom gibi görünür; ancak algoritma analizinde karmaşıklık **girdinin sayısal değerine göre değil, girdiyi temsil etmek için gereken bit uzunluğuna ($L$) göre** tanımlanır:

- Kapasite $W$'yi ikilik sistemde kodlamak için yalnızca $b = \lfloor \log_2 W \rfloor + 1$ bit gerekir.
- Dolayısıyla $W \ge 2^{b - 1}$ olduğundan, $n \cdot W$ ifadesi girdi uzunluğu $b$'ye göre **üsteldir**:
  $$\Theta(nW) = \Theta\!\left(n \cdot 2^b\right)$$

Somut olarak kapasite $W$'nin ikilik uzunluğu yalnızca 10 bit arttırıldığında (örneğin $W = 10^3$'ten $W = 10^6$'ya çıktığında), girdi dosyası neredeyse hiç büyümediği halde DP'nin zaman ve bellek ihtiyacı yaklaşık $1000$ kat artar. Bu nedenle $\Theta(nW)$ **gerçek polinom zaman değildir**; girdi *değerine* göre polinom, girdi *boyutuna* göre üstel olduğu için **sözde polinom (pseudo-polynomial)** zaman olarak adlandırılır.

---

## Yaklaşımların özet karşılaştırması

| Yaklaşım | Zaman Karmaşıklığı | Ek Bellek | Kesin En İyi Garanti | Öne Çıkan Özellik |
|---|---|---|---|---|
| **Kaba Kuvvet (Brute Force)** | $\Theta(n \cdot 2^n)$ | $O(n)$ | Var | Küçük $n$ için referans; $n > 22$ sonrası pratikte hızla kullanılamaz |
| **Açgözlü (Greedy)** | $\Theta(n \log n)$ | $O(n)$ | Yok | Çok hızlı; ancak 0/1 kısıtında en iyi çözümü kaçırabilir |
| **Budamalı Geri İzleme** | En kötü $O(n \cdot 2^n)$ | $O(n)$ | Var | İlişkisiz veride çok hızlı; güçlü ilişkili veride budama zayıflar |
| **DP Top-Down (Memoization)** | $O(nW)$ | $O(nW)$ | Var | Yalnızca erişilen durumları hesaplar; özyineleme ve `dict` yükü vardır |
| **DP Bottom-Up (Tabulation)** | $\Theta(nW)$ | $\Theta(nW)$ | Var | Özyinelemesiz, düşük sabit çarpanlı; büyük $W$'de bellek/zaman artar |

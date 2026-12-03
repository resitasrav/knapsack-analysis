# Kuramsal Fonksiyonlara Oran Tabloları

Her değer 5 tekrarın ortalamasıdır. Bir algoritmanın çalışma süresi $T(n) \in \Theta(f(n))$ ise $T(n) / f(n)$ oranı girdi büyüdükçe dar bir sabit aralığa yaklaşır.

## Kaba Kuvvet (Brute Force) — $T(\text{ns}) / 2^n$

| Veri Türü | n | W | Ort. Süre (ms) | 2^n | Süre (ns) / (2^n) |
|---|---:|---:|---:|---:|---:|
| strongly_correlated | 10 | 500 | 0.7460 | 1,024.0 | 728.55 |
| strongly_correlated | 14 | 500 | 14.7574 | 16,384.0 | 900.72 |
| strongly_correlated | 16 | 500 | 79.1900 | 65,536.0 | 1208.34 |
| strongly_correlated | 18 | 500 | 341.3117 | 262,144.0 | 1302.00 |
| strongly_correlated | 20 | 500 | 1737.5557 | 1,048,576.0 | 1657.06 |
| strongly_correlated | 22 | 500 | 11621.5654 | 4,194,304.0 | 2770.80 |
| uncorrelated | 10 | 500 | 0.9395 | 1,024.0 | 917.52 |
| uncorrelated | 14 | 500 | 17.8763 | 16,384.0 | 1091.08 |
| uncorrelated | 16 | 500 | 86.5507 | 65,536.0 | 1320.66 |
| uncorrelated | 18 | 500 | 367.9255 | 262,144.0 | 1403.52 |
| uncorrelated | 20 | 500 | 2090.7321 | 1,048,576.0 | 1993.88 |
| uncorrelated | 22 | 500 | 8278.0424 | 4,194,304.0 | 1973.64 |

## Açgözlü (Greedy) — $T(\text{ns}) / (n \log_2 n)$

| Veri Türü | n | W | Ort. Süre (ms) | n log2 n | Süre (ns) / (n log2 n) |
|---|---:|---:|---:|---:|---:|
| strongly_correlated | 10 | 500 | 0.0034 | 33.2 | 101.75 |
| strongly_correlated | 14 | 500 | 0.0040 | 53.3 | 74.67 |
| strongly_correlated | 16 | 500 | 0.0066 | 64.0 | 102.81 |
| strongly_correlated | 18 | 500 | 0.0050 | 75.1 | 67.15 |
| strongly_correlated | 20 | 500 | 0.0069 | 86.4 | 79.59 |
| strongly_correlated | 22 | 500 | 0.0201 | 98.1 | 204.88 |
| strongly_correlated | 30 | 1000 | 0.0215 | 147.2 | 146.32 |
| strongly_correlated | 40 | 1000 | 0.0254 | 212.9 | 119.41 |
| strongly_correlated | 50 | 1000 | 0.0388 | 282.2 | 137.57 |
| strongly_correlated | 100 | 1000 | 0.0609 | 664.4 | 91.72 |
| strongly_correlated | 250 | 1000 | 0.0508 | 1,991.4 | 25.53 |
| strongly_correlated | 250 | 2500 | 0.1995 | 1,991.4 | 100.20 |
| strongly_correlated | 250 | 5000 | 0.0808 | 1,991.4 | 40.58 |
| strongly_correlated | 250 | 10000 | 0.0637 | 1,991.4 | 31.99 |
| strongly_correlated | 500 | 5000 | 0.5156 | 4,482.9 | 115.02 |
| strongly_correlated | 1000 | 10000 | 0.4288 | 9,965.8 | 43.02 |
| uncorrelated | 10 | 500 | 0.0057 | 33.2 | 171.59 |
| uncorrelated | 14 | 500 | 0.0057 | 53.3 | 107.31 |
| uncorrelated | 16 | 500 | 0.0057 | 64.0 | 88.44 |
| uncorrelated | 18 | 500 | 0.0056 | 75.1 | 74.61 |
| uncorrelated | 20 | 500 | 0.0069 | 86.4 | 79.59 |
| uncorrelated | 22 | 500 | 0.0073 | 98.1 | 74.61 |
| uncorrelated | 30 | 1000 | 0.0092 | 147.2 | 62.63 |
| uncorrelated | 40 | 1000 | 0.0093 | 212.9 | 43.50 |
| uncorrelated | 50 | 1000 | 0.0132 | 282.2 | 46.78 |
| uncorrelated | 100 | 1000 | 0.0873 | 664.4 | 131.43 |
| uncorrelated | 250 | 1000 | 0.0900 | 1,991.4 | 45.20 |
| uncorrelated | 250 | 2500 | 0.0967 | 1,991.4 | 48.57 |
| uncorrelated | 250 | 5000 | 0.0744 | 1,991.4 | 37.38 |
| uncorrelated | 250 | 10000 | 0.0687 | 1,991.4 | 34.51 |
| uncorrelated | 500 | 5000 | 0.1679 | 4,482.9 | 37.45 |
| uncorrelated | 1000 | 10000 | 0.9016 | 9,965.8 | 90.47 |

## DP Bottom-Up — $T(\text{ns}) / (n \cdot W)$

| Veri Türü | n | W | Ort. Süre (ms) | nW | Süre (ns) / (nW) |
|---|---:|---:|---:|---:|---:|
| strongly_correlated | 10 | 500 | 0.5132 | 5,000.0 | 102.64 |
| strongly_correlated | 14 | 500 | 0.6987 | 7,000.0 | 99.81 |
| strongly_correlated | 16 | 500 | 1.0843 | 8,000.0 | 135.54 |
| strongly_correlated | 18 | 500 | 1.1027 | 9,000.0 | 122.52 |
| strongly_correlated | 20 | 500 | 1.2942 | 10,000.0 | 129.42 |
| strongly_correlated | 22 | 500 | 2.9761 | 11,000.0 | 270.55 |
| strongly_correlated | 30 | 1000 | 11.2721 | 30,000.0 | 375.74 |
| strongly_correlated | 40 | 1000 | 13.7692 | 40,000.0 | 344.23 |
| strongly_correlated | 50 | 1000 | 18.3046 | 50,000.0 | 366.09 |
| strongly_correlated | 100 | 1000 | 37.6743 | 100,000.0 | 376.74 |
| strongly_correlated | 250 | 1000 | 27.1269 | 250,000.0 | 108.51 |
| strongly_correlated | 250 | 2500 | 241.7509 | 625,000.0 | 386.80 |
| strongly_correlated | 250 | 5000 | 147.1383 | 1,250,000.0 | 117.71 |
| strongly_correlated | 250 | 10000 | 318.7328 | 2,500,000.0 | 127.49 |
| strongly_correlated | 500 | 5000 | 1193.8961 | 2,500,000.0 | 477.56 |
| strongly_correlated | 1000 | 10000 | 2425.4540 | 10,000,000.0 | 242.55 |
| uncorrelated | 10 | 500 | 0.7258 | 5,000.0 | 145.15 |
| uncorrelated | 14 | 500 | 0.7879 | 7,000.0 | 112.56 |
| uncorrelated | 16 | 500 | 0.9855 | 8,000.0 | 123.19 |
| uncorrelated | 18 | 500 | 1.1967 | 9,000.0 | 132.96 |
| uncorrelated | 20 | 500 | 1.5319 | 10,000.0 | 153.19 |
| uncorrelated | 22 | 500 | 1.6602 | 11,000.0 | 150.92 |
| uncorrelated | 30 | 1000 | 4.1073 | 30,000.0 | 136.91 |
| uncorrelated | 40 | 1000 | 6.0454 | 40,000.0 | 151.14 |
| uncorrelated | 50 | 1000 | 6.5484 | 50,000.0 | 130.97 |
| uncorrelated | 100 | 1000 | 14.4094 | 100,000.0 | 144.09 |
| uncorrelated | 250 | 1000 | 36.2769 | 250,000.0 | 145.11 |
| uncorrelated | 250 | 2500 | 117.7091 | 625,000.0 | 188.33 |
| uncorrelated | 250 | 5000 | 194.0341 | 1,250,000.0 | 155.23 |
| uncorrelated | 250 | 10000 | 420.1261 | 2,500,000.0 | 168.05 |
| uncorrelated | 500 | 5000 | 446.9037 | 2,500,000.0 | 178.76 |
| uncorrelated | 1000 | 10000 | 1781.0670 | 10,000,000.0 | 178.11 |

## DP Top-Down — $T(\text{ns}) / (n \cdot W)$

| Veri Türü | n | W | Ort. Süre (ms) | nW | Süre (ns) / (nW) |
|---|---:|---:|---:|---:|---:|
| strongly_correlated | 10 | 500 | 0.2456 | 5,000.0 | 49.12 |
| strongly_correlated | 14 | 500 | 0.7927 | 7,000.0 | 113.24 |
| strongly_correlated | 16 | 500 | 2.8898 | 8,000.0 | 361.23 |
| strongly_correlated | 18 | 500 | 1.7933 | 9,000.0 | 199.25 |
| strongly_correlated | 20 | 500 | 2.6574 | 10,000.0 | 265.74 |
| strongly_correlated | 22 | 500 | 5.4847 | 11,000.0 | 498.61 |
| strongly_correlated | 30 | 1000 | 23.0881 | 30,000.0 | 769.60 |
| strongly_correlated | 40 | 1000 | 36.5772 | 40,000.0 | 914.43 |
| strongly_correlated | 50 | 1000 | 58.3285 | 50,000.0 | 1166.57 |
| strongly_correlated | 100 | 1000 | 122.4623 | 100,000.0 | 1224.62 |
| strongly_correlated | 250 | 1000 | 127.6819 | 250,000.0 | 510.73 |
| strongly_correlated | 250 | 2500 | 1296.2226 | 625,000.0 | 2073.96 |
| strongly_correlated | 250 | 5000 | 710.9665 | 1,250,000.0 | 568.77 |
| strongly_correlated | 250 | 10000 | 1861.1285 | 2,500,000.0 | 744.45 |
| strongly_correlated | 500 | 5000 | 6386.0007 | 2,500,000.0 | 2554.40 |
| strongly_correlated | 1000 | 10000 | 19124.3628 | 10,000,000.0 | 1912.44 |
| uncorrelated | 10 | 500 | 0.3264 | 5,000.0 | 65.28 |
| uncorrelated | 14 | 500 | 1.1573 | 7,000.0 | 165.33 |
| uncorrelated | 16 | 500 | 1.3250 | 8,000.0 | 165.62 |
| uncorrelated | 18 | 500 | 2.2314 | 9,000.0 | 247.93 |
| uncorrelated | 20 | 500 | 2.7786 | 10,000.0 | 277.86 |
| uncorrelated | 22 | 500 | 3.5515 | 11,000.0 | 322.86 |
| uncorrelated | 30 | 1000 | 8.7216 | 30,000.0 | 290.72 |
| uncorrelated | 40 | 1000 | 17.2721 | 40,000.0 | 431.80 |
| uncorrelated | 50 | 1000 | 20.2795 | 50,000.0 | 405.59 |
| uncorrelated | 100 | 1000 | 62.6010 | 100,000.0 | 626.01 |
| uncorrelated | 250 | 1000 | 1871.1249 | 250,000.0 | 7484.50 |
| uncorrelated | 250 | 2500 | 600.8843 | 625,000.0 | 961.41 |
| uncorrelated | 250 | 5000 | 985.3964 | 1,250,000.0 | 788.32 |
| uncorrelated | 250 | 10000 | 2218.6424 | 2,500,000.0 | 887.46 |
| uncorrelated | 500 | 5000 | 3027.7104 | 2,500,000.0 | 1211.08 |
| uncorrelated | 1000 | 10000 | 14382.5369 | 10,000,000.0 | 1438.25 |

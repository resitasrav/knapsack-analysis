"""Hocanın önünde bilgisayarda canlı gösterim yapmak için etkileşimli menü.

PowerPoint olmadan tüm algoritmaları, süre ölçümlerini, 102 doğruluk testini,
gerçek 50 ürünlü robotik uygulamasını ve grafikleri canlı çalıştırır.

Çalıştırma: `canli_demo.bat` dosyasına çift tıkla veya terminalde `.\\canli_demo.bat` yaz.
"""

import csv
import os
import subprocess
import sys
import unittest
from collections import defaultdict
from pathlib import Path

from algorithms import backtracking, brute_force, dp_bottom_up, dp_top_down, greedy
from application.budget_selection import load_components
from models.item import Item
from utils.data_generator import generate_items
from utils.metrics import greedy_deviation_percent, measure_runtime

PROJE_KOKU = Path(__file__).resolve().parent


def baslik(metin: str) -> None:
    print("\n" + "=" * 78)
    print(f"  {metin}")
    print("=" * 78)


def demo_1_karsi_ornek() -> None:
    """5 algoritmayı el örneğinde ve Greedy'nin kaçırdığı karşı örnekte canlı çalıştırır."""
    baslik("1) EL ÖRNEKLERİ VE AÇGÖZLÜ (GREEDY) KARŞI ÖRNEĞİ")

    senaryolar = [
        (
            "Klasik Küçük Örnek (W = 5)",
            5,
            [Item(1, 2, 6), Item(2, 3, 10), Item(3, 4, 12)],
        ),
        (
            "Karşı Örnek — Greedy En İyiyi Kaçırır (W = 10)",
            10,
            [Item(1, 6, 60), Item(2, 5, 45), Item(3, 5, 45)],
        ),
    ]

    cozuculer = [
        ("Brute Force", brute_force.solve),
        ("Greedy", greedy.solve),
        ("Backtracking", backtracking.solve),
        ("DP Top-Down", dp_top_down.solve),
        ("DP Bottom-Up", dp_bottom_up.solve),
    ]

    for ad, kapasite, nesneler in senaryolar:
        print(f"\n--- {ad} ---")
        for item in nesneler:
            print(
                f"  Nesne {item.id}: ağırlık={item.weight}, değer={item.value}, "
                f"oran={item.value / item.weight:.2f}"
            )
        print(f"\n{'Algoritma':<15} {'Değer':>8} {'Ağırlık':>9} {'Süre (ms)':>11}  Seçilen ID'ler")
        print("-" * 64)
        optimal = None
        for isim, solver in cozuculer:
            sonuc, ns = measure_runtime(solver, nesneler, kapasite)
            if isim == "Brute Force":
                optimal = sonuc.total_value
            idler = [x.id for x in sonuc.selected_items]
            not_str = ""
            if isim == "Greedy" and optimal is not None and sonuc.total_value < optimal:
                sapma = greedy_deviation_percent(optimal, sonuc.total_value)
                not_str = f"  <-- %{sapma:.2f} sapma!"
            print(
                f"{isim:<15} {sonuc.total_value:>8} {sonuc.total_weight:>9} "
                f"{ns / 1_000_000:>11.4f}  {idler}{not_str}"
            )


def demo_2_otomatik_testler() -> None:
    """102 rastgele örnek + uç durumlar içeren resmi unittest paketini canlı çalıştırır."""
    baslik("2) OTOMATİK DOĞRULUK TESTLERİ (102 RASTGELE ÖRNEK, n <= 20)")
    suite = unittest.defaultTestLoader.discover(str(PROJE_KOKU / "tests"))
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


def demo_3_canli_hiz_ve_davranis() -> None:
    """Hocanın önünde ~4 saniyede 4 kritik kuramsal davranışı canlı ölçer."""
    baslik("3) CANLI PERFORMANS, BUDAMA VE SÖZDE POLİNOM GÖSTERİMİ")

    # 3A: Brute Force vs Backtracking (n = 18)
    print("\n[A] Kaba Kuvvet (2^n) vs Budamalı Geri İzleme (n = 18, W = 500, Uncorrelated)")
    nesneler_18 = generate_items(18, "uncorrelated", seed=2026)
    for isim, solver in [
        ("Brute Force", brute_force.solve),
        ("Backtracking", backtracking.solve),
        ("DP Bottom-Up", dp_bottom_up.solve),
        ("Greedy", greedy.solve),
    ]:
        sonuc, ns = measure_runtime(solver, nesneler_18, 500)
        print(f"  {isim:<14}: değer={sonuc.total_value:<6} süre={ns / 1_000_000:9.3f} ms")

    # 3B: Backtracking'in iki veri türündeki çarpıcı farkı (n = 50, W = 1000)
    print("\n[B] Backtracking Dağılım Farkı (n = 50, W = 1000): Uncorrelated vs Strongly Correlated")
    for veri_turu in ("uncorrelated", "strongly_correlated"):
        nesneler_50 = generate_items(50, veri_turu, seed=2026)
        r_bt, ns_bt = measure_runtime(backtracking.solve, nesneler_50, 1000)
        r_dp, ns_dp = measure_runtime(dp_bottom_up.solve, nesneler_50, 1000)
        r_gr, ns_gr = measure_runtime(greedy.solve, nesneler_50, 1000)
        sapma = greedy_deviation_percent(r_dp.total_value, r_gr.total_value)
        print(
            f"  {veri_turu:<20} -> Backtracking={ns_bt/1e6:7.2f} ms | "
            f"DP Bottom-Up={ns_dp/1e6:6.2f} ms | Greedy sapma=%{sapma:.2f} "
            f"(optimal={r_dp.total_value})"
        )

    # 3C: Sözde Polinom (n = 250 sabit, W 10 kat artıyor)
    print("\n[C] Sözde Polinom Kanıtı (n = 250 sabit, W = 1000 -> 5000 -> 10000)")
    nesneler_250 = generate_items(250, "uncorrelated", seed=2026)
    for w in (1000, 5000, 10000):
        r_dp, ns_dp = measure_runtime(dp_bottom_up.solve, nesneler_250, w)
        r_gr, ns_gr = measure_runtime(greedy.solve, nesneler_250, w)
        oran = ns_dp / (250 * w)
        print(
            f"  W = {w:<5} -> DP Bottom-Up={ns_dp/1e6:7.2f} ms "
            f"(ns/nW = {oran:6.1f}) | Greedy={ns_gr/1e6:6.3f} ms"
        )

    # 3D: DP Top-Down vs Bottom-Up (n = 500, W = 2500)
    print("\n[D] DP Top-Down (Memoization) vs DP Bottom-Up (Tabulation) (n = 500, W = 2500)")
    nesneler_500 = generate_items(500, "uncorrelated", seed=2026)
    r_bu, ns_bu = measure_runtime(dp_bottom_up.solve, nesneler_500, 2500)
    r_td, ns_td = measure_runtime(dp_top_down.solve, nesneler_500, 2500)
    print(f"  DP Bottom-Up : değer={r_bu.total_value} | süre={ns_bu/1e6:8.2f} ms")
    print(f"  DP Top-Down  : değer={r_td.total_value} | süre={ns_td/1e6:8.2f} ms  ({ns_td/ns_bu:.1f}x daha yavaş)")


def demo_4_robotik_uygulama() -> None:
    """50 ürünlü gerçek robotik komponent bütçe seçimini canlı çalıştırır."""
    baslik("4) GERÇEK HAYAT UYGULAMASI: 50 ROBOTİK KOMPONENT BÜTÇE SEÇİMİ")
    csv_yolu = PROJE_KOKU / "application" / "components.csv"
    bilesenler = load_components(csv_yolu)
    bilesen_map = {b.item_id: b for b in bilesenler}
    nesneler = [Item(b.item_id, b.price_try, b.benefit_score) for b in bilesenler]
    toplam_katalog = sum(b.price_try for b in bilesenler)
    print(f"Toplam aday ürün: {len(bilesenler)} | Katalog toplamı: {toplam_katalog:,} TL")

    butce_girdisi = input(
        "\nBütçe (TL) gir [Enter = varsayılan 127218 ve 25000 karşılaştırması]: "
    ).strip()

    if butce_girdisi:
        try:
            butceler = [int(butce_girdisi)]
        except ValueError:
            print("Geçersiz sayı; varsayılan bütçeler çalıştırılıyor.")
            butceler = [127218, 25000]
    else:
        butceler = [127218, 25000]

    for butce in butceler:
        rg, ns_g = measure_runtime(greedy.solve, nesneler, butce)
        rd, ns_d = measure_runtime(dp_bottom_up.solve, nesneler, butce)
        sapma = greedy_deviation_percent(rd.total_value, rg.total_value)
        print(f"\n--- Bütçe: {butce:,} TL ---")
        print(
            f"  Greedy       : {len(rg.selected_items):2d} ürün | {rg.total_weight:>7,} TL "
            f"(kalan {butce - rg.total_weight:>6,} TL) | Fayda={rg.total_value} | {ns_g/1e6:.3f} ms"
        )
        print(
            f"  DP Bottom-Up : {len(rd.selected_items):2d} ürün | {rd.total_weight:>7,} TL "
            f"(kalan {butce - rd.total_weight:>6,} TL) | Fayda={rd.total_value} | {ns_d/1e6:.2f} ms"
        )
        print(f"  => DP kazancı: +{rd.total_value - rg.total_value} puan | Greedy sapması: %{sapma:.2f}")

        g_ids = {x.id for x in rg.selected_items}
        d_ids = {x.id for x in rd.selected_items}
        for b in [bilesen_map[i] for i in sorted(g_ids - d_ids)]:
            print(f"     [-] Sadece Greedy aldı: {b.code} {b.name} ({b.price_try:,} TL, fayda={b.benefit_score})")
        for b in [bilesen_map[i] for i in sorted(d_ids - g_ids)]:
            print(f"     [+] Sadece DP aldı    : {b.code} {b.name} ({b.price_try:,} TL, fayda={b.benefit_score})")


def demo_5_kayitli_benchmark_ozeti() -> None:
    """results/benchmark_results.csv içindeki 630 ölçümün özetini ekrana basar."""
    baslik("5) KAYITLI 630 ÖLÇÜMLÜK DENEY VERİSİ ÖZETİ (5 TEKRAR ORTALAMASI)")
    csv_yolu = PROJE_KOKU / "results" / "benchmark_results.csv"
    with csv_yolu.open("r", encoding="utf-8") as f:
        satirlar = list(csv.DictReader(f))

    gruplar: dict[tuple[str, int, int, str], list[tuple[float, float]]] = defaultdict(list)
    for r in satirlar:
        gruplar[(r["data_type"], int(r["n"]), int(r["capacity"]), r["algorithm"])].append(
            (float(r["runtime_ms"]), float(r["deviation_percent"]))
        )

    secme = [
        (10, 500, "brute_force"),
        (20, 500, "brute_force"),
        (22, 500, "brute_force"),
        (50, 1000, "backtracking"),
        (100, 1000, "dp_bottom_up"),
        (250, 1000, "dp_bottom_up"),
        (250, 10000, "dp_bottom_up"),
        (1000, 10000, "dp_bottom_up"),
        (1000, 10000, "dp_top_down"),
        (1000, 10000, "greedy"),
    ]
    print(f"Toplam ölçüm satırı: {len(satirlar)}\n")
    print(f"{'Veri Türü':<20} {'n':>4} {'W':>6} {'Algoritma':<14} {'Ort. Süre (ms)':>15} {'Greedy Sapma':>13}")
    print("-" * 78)
    for vt in ("uncorrelated", "strongly_correlated"):
        for n, w, algo in secme:
            liste = gruplar[(vt, n, w, algo)]
            ort_ms = sum(x[0] for x in liste) / len(liste)
            ort_sapma = sum(x[1] for x in liste) / len(liste)
            print(f"{vt:<20} {n:>4} {w:>6} {algo:<14} {ort_ms:>15.3f} {ort_sapma:>12.3f}%")


def demo_6_grafikleri_ac() -> None:
    """results/graphs klasörünü ve 4 PNG grafiğini Windows'ta açar."""
    grafik_klasoru = PROJE_KOKU / "results" / "graphs"
    print(f"\nGrafikler klasörü açılıyor: {grafik_klasoru}")
    if sys.platform == "win32":
        os.startfile(str(grafik_klasoru))
    else:
        subprocess.run(["xdg-open", str(grafik_klasoru)], check=False)


def main() -> None:
    secenekler = {
        "1": ("El örnekleri & Greedy karşı örneği (5 algoritma yan yana)", demo_1_karsi_ornek),
        "2": ("Otomatik doğruluk testleri (102 rastgele örnek, unittest)", demo_2_otomatik_testler),
        "3": ("Canlı hız, budama ve sözde polinom gösterimi (~4 saniye)", demo_3_canli_hiz_ve_davranis),
        "4": ("Gerçek hayat uygulaması: 50 robotik komponent bütçe seçimi", demo_4_robotik_uygulama),
        "5": ("Kayıtlı 630 ölçümlük benchmark özet tablosu", demo_5_kayitli_benchmark_ozeti),
        "6": ("Üretilen 4 PNG grafiğini klasörde aç", demo_6_grafikleri_ac),
    }

    # Komut satırından --hepsi verilirse menü beklemeden 1, 2, 3, 5'i doğrulama amaçlı çalıştır
    if "--smoke" in sys.argv:
        demo_1_karsi_ornek()
        demo_3_canli_hiz_ve_davranis()
        demo_5_kayitli_benchmark_ozeti()
        return

    while True:
        print("\n" + "#" * 78)
        print("  0/1 SIRT ÇANTASI PROJESİ — CANLI BİLGİSAYAR GÖSTERİM MENÜSÜ")
        print("#" * 78)
        for tus, (aciklama, _) in secenekler.items():
            print(f"  [{tus}] {aciklama}")
        print("  [0] Çıkış")

        secim = input("\nSeçiminiz (0-6): ").strip()
        if secim == "0":
            print("Çıkış yapıldı.")
            break
        if secim in secenekler:
            secenekler[secim][1]()
            input("\nDevam etmek için Enter'a bas...")
        else:
            print("Geçersiz seçim, lütfen 0 ile 6 arasında bir sayı gir.")


if __name__ == "__main__":
    main()

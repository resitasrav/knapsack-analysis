"""Performans deneylerini yürütür ve sonuçları CSV dosyasına kaydeder."""

import csv
from pathlib import Path

from algorithms import backtracking, brute_force, dp_bottom_up, dp_top_down, greedy
from utils.data_generator import generate_items
from utils.metrics import greedy_deviation_percent, measure_runtime

TEKRAR_SAYISI = 5

DENEY_KOSULLARI: list[tuple[int, int]] = [
    # Küçük ölçek (5 algoritma)
    (10, 500),
    (14, 500),
    (16, 500),
    (18, 500),
    (20, 500),
    (22, 500),
    # Orta ölçek (Brute Force hariç 4 algoritma)
    (30, 1000),
    (40, 1000),
    (50, 1000),
    # Büyük ölçek (Greedy + DP)
    (100, 1000),
    (250, 2500),
    (500, 5000),
    (1000, 10000),
    # Sözde polinom (Pseudo-polynomial) kanıtı: n sabit, W artıyor
    (250, 1000),
    (250, 5000),
    (250, 10000),
]

CSV_SUTUNLARI = [
    "data_type",
    "n",
    "capacity",
    "repeat",
    "seed",
    "algorithm",
    "runtime_ns",
    "runtime_ms",
    "total_value",
    "total_weight",
    "optimal_value",
    "greedy_value",
    "deviation_percent",
]


def run_benchmark(output_path: Path, *, seed: int) -> None:
    """Verilen tohumla deneyleri yürütür ve sonuçları CSV yoluna yazar."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    sayac = 0

    with output_path.open("w", newline="", encoding="utf-8") as csv_dosyasi:
        yazici = csv.DictWriter(csv_dosyasi, fieldnames=CSV_SUTUNLARI)
        yazici.writeheader()

        for veri_turu in ("uncorrelated", "strongly_correlated"):
            for n, kapasite in DENEY_KOSULLARI:
                print(f"Çalışıyor -> tür={veri_turu}, n={n}, W={kapasite}", flush=True)

                for tekrar in range(1, TEKRAR_SAYISI + 1):
                    sayac += 1
                    aktif_tohum = seed + sayac
                    nesneler = generate_items(n, veri_turu, seed=aktif_tohum)

                    cozuculer = []
                    if n <= 22:
                        cozuculer.append(("brute_force", brute_force.solve))
                    if n <= 50:
                        cozuculer.append(("backtracking", backtracking.solve))
                    cozuculer.extend(
                        [
                            ("greedy", greedy.solve),
                            ("dp_top_down", dp_top_down.solve),
                            ("dp_bottom_up", dp_bottom_up.solve),
                        ]
                    )

                    olcumler = {}
                    for algo_adi, solver in cozuculer:
                        sonuc, sure_ns = measure_runtime(solver, nesneler, kapasite)
                        olcumler[algo_adi] = (sonuc, sure_ns)

                    optimal_deger = olcumler["dp_bottom_up"][0].total_value
                    greedy_deger = olcumler["greedy"][0].total_value
                    sapma_yuzdesi = greedy_deviation_percent(optimal_deger, greedy_deger)

                    for algo_adi, (sonuc, sure_ns) in olcumler.items():
                        yazici.writerow(
                            {
                                "data_type": veri_turu,
                                "n": n,
                                "capacity": kapasite,
                                "repeat": tekrar,
                                "seed": aktif_tohum,
                                "algorithm": algo_adi,
                                "runtime_ns": sure_ns,
                                "runtime_ms": round(sure_ns / 1_000_000, 6),
                                "total_value": sonuc.total_value,
                                "total_weight": sonuc.total_weight,
                                "optimal_value": optimal_deger,
                                "greedy_value": greedy_deger,
                                "deviation_percent": round(sapma_yuzdesi, 4),
                            }
                        )

    print(f"\nTamamlandı! Sonuçlar kaydedildi: {output_path}", flush=True)


if __name__ == "__main__":
    run_benchmark(Path("results/benchmark_results.csv"), seed=2026)

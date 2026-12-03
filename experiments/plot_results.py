"""Ölçüm CSV dosyasından Matplotlib grafikleri ve kuramsal oran tabloları üretir."""

import csv
import math
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ANA_KOSULLAR: set[tuple[int, int]] = {
    (10, 500),
    (14, 500),
    (16, 500),
    (18, 500),
    (20, 500),
    (22, 500),
    (30, 1000),
    (40, 1000),
    (50, 1000),
    (100, 1000),
    (250, 2500),
    (500, 5000),
    (1000, 10000),
}

ALGO_ETIKETLERI = {
    "brute_force": "Brute Force (Kaba Kuvvet)",
    "backtracking": "Backtracking (Budamalı)",
    "greedy": "Greedy (Açgözlü)",
    "dp_top_down": "DP Top-Down (Memoization)",
    "dp_bottom_up": "DP Bottom-Up (Tabulation)",
}

ALGO_RENKLERI = {
    "brute_force": "#d62728",
    "backtracking": "#ff7f0e",
    "greedy": "#2ca02c",
    "dp_top_down": "#1f77b4",
    "dp_bottom_up": "#9467bd",
}

ALGO_ISARETCILERI = {
    "brute_force": "o",
    "backtracking": "s",
    "greedy": "^",
    "dp_top_down": "D",
    "dp_bottom_up": "v",
}


def _csv_oku_ve_ortala(
    csv_yolu: Path,
) -> dict[tuple[str, int, int, str], dict[str, float]]:
    gruplar: dict[tuple[str, int, int, str], list[dict[str, float]]] = defaultdict(list)

    with csv_yolu.open("r", encoding="utf-8") as f:
        okuyucu = csv.DictReader(f)
        for satir in okuyucu:
            anahtar = (
                satir["data_type"],
                int(satir["n"]),
                int(satir["capacity"]),
                satir["algorithm"],
            )
            gruplar[anahtar].append(
                {
                    "runtime_ns": float(satir["runtime_ns"]),
                    "runtime_ms": float(satir["runtime_ms"]),
                    "deviation_percent": float(satir["deviation_percent"]),
                }
            )

    ortalamalar: dict[tuple[str, int, int, str], dict[str, float]] = {}
    for anahtar, kayitlar in gruplar.items():
        adet = len(kayitlar)
        ortalamalar[anahtar] = {
            "runtime_ns": sum(k["runtime_ns"] for k in kayitlar) / adet,
            "runtime_ms": sum(k["runtime_ms"] for k in kayitlar) / adet,
            "deviation_percent": sum(k["deviation_percent"] for k in kayitlar) / adet,
        }

    return ortalamalar


def _sure_grafikleri_ciz(
    ortalamalar: dict[tuple[str, int, int, str], dict[str, float]],
    cikti_klasoru: Path,
) -> None:
    veri_basliklari = {
        "uncorrelated": "İlişkisiz Veri (Uncorrelated)",
        "strongly_correlated": "Güçlü İlişkili Veri (Strongly Correlated)",
    }

    for veri_turu, baslik in veri_basliklari.items():
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

        # Sol panel: Küçük-Orta ölçek (n <= 50)
        for algo in ("brute_force", "backtracking", "greedy", "dp_top_down", "dp_bottom_up"):
            noktalar = sorted(
                (n, deger["runtime_ms"])
                for (vt, n, w, a), deger in ortalamalar.items()
                if vt == veri_turu and a == algo and (n, w) in ANA_KOSULLAR and n <= 50
            )
            if noktalar:
                xs, ys = zip(*noktalar)
                ax1.plot(
                    xs,
                    ys,
                    label=ALGO_ETIKETLERI[algo],
                    color=ALGO_RENKLERI[algo],
                    marker=ALGO_ISARETCILERI[algo],
                    linewidth=2,
                )

        ax1.set_title(f"{baslik} — Küçük ve Orta Ölçek (n ≤ 50)")
        ax1.set_xlabel("Nesne Sayısı (n)")
        ax1.set_ylabel("Ortalama Süre (ms) [Log Ölçek]")
        ax1.set_yscale("log")
        ax1.grid(True, which="both", linestyle="--", alpha=0.4)
        ax1.legend(fontsize=8)

        # Sağ panel: Büyük ölçek (n >= 100)
        for algo in ("greedy", "dp_top_down", "dp_bottom_up"):
            noktalar = sorted(
                (n, deger["runtime_ms"])
                for (vt, n, w, a), deger in ortalamalar.items()
                if vt == veri_turu and a == algo and (n, w) in ANA_KOSULLAR and n >= 100
            )
            if noktalar:
                xs, ys = zip(*noktalar)
                ax2.plot(
                    xs,
                    ys,
                    label=ALGO_ETIKETLERI[algo],
                    color=ALGO_RENKLERI[algo],
                    marker=ALGO_ISARETCILERI[algo],
                    linewidth=2,
                )

        ax2.set_title(f"{baslik} — Büyük Ölçek (100 ≤ n ≤ 1000)")
        ax2.set_xlabel("Nesne Sayısı (n)")
        ax2.set_ylabel("Ortalama Süre (ms) [Log Ölçek]")
        ax2.set_yscale("log")
        ax2.grid(True, which="both", linestyle="--", alpha=0.4)
        ax2.legend(fontsize=8)

        fig.tight_layout()
        fig.savefig(cikti_klasoru / f"runtime_vs_n_{veri_turu}.png", dpi=200)
        plt.close(fig)


def _sozde_polinom_grafigi_ciz(
    ortalamalar: dict[tuple[str, int, int, str], dict[str, float]],
    cikti_klasoru: Path,
) -> None:
    fig, eksenler = plt.subplots(1, 2, figsize=(13, 5))
    paneller = [
        ("uncorrelated", "İlişkisiz Veri (n = 250 Sabit)"),
        ("strongly_correlated", "Güçlü İlişkili Veri (n = 250 Sabit)"),
    ]

    for ax, (veri_turu, baslik) in zip(eksenler, paneller):
        for algo in ("dp_top_down", "dp_bottom_up", "greedy"):
            noktalar = sorted(
                (w, deger["runtime_ms"])
                for (vt, n, w, a), deger in ortalamalar.items()
                if vt == veri_turu and a == algo and n == 250
            )
            if noktalar:
                ws, ys = zip(*noktalar)
                ax.plot(
                    ws,
                    ys,
                    label=ALGO_ETIKETLERI[algo],
                    color=ALGO_RENKLERI[algo],
                    marker=ALGO_ISARETCILERI[algo],
                    linewidth=2,
                )

        ax.set_title(baslik)
        ax.set_xlabel("Kapasite (W)")
        ax.set_ylabel("Ortalama Süre (ms)")
        ax.grid(True, linestyle="--", alpha=0.4)
        ax.legend(fontsize=8)

    fig.suptitle("Sözde Polinom Davranış Kanıtı: n = 250 Sabitken Kapasiteye (W) Göre Süre", fontsize=12)
    fig.tight_layout()
    fig.savefig(cikti_klasoru / "pseudo_polynomial_n250.png", dpi=200)
    plt.close(fig)


def _sapma_grafigi_ciz(
    ortalamalar: dict[tuple[str, int, int, str], dict[str, float]],
    cikti_klasoru: Path,
) -> None:
    fig, ax = plt.subplots(figsize=(9, 5))
    stiller = [
        ("uncorrelated", "İlişkisiz (Uncorrelated)", "#1f77b4", "o"),
        ("strongly_correlated", "Güçlü İlişkili (Strongly Correlated)", "#d62728", "s"),
    ]

    for veri_turu, etiket, renk, isaretci in stiller:
        noktalar = sorted(
            (n, deger["deviation_percent"])
            for (vt, n, w, a), deger in ortalamalar.items()
            if vt == veri_turu and a == "greedy" and (n, w) in ANA_KOSULLAR
        )
        if noktalar:
            xs, ys = zip(*noktalar)
            ax.plot(xs, ys, label=etiket, color=renk, marker=isaretci, linewidth=2)

    ax.set_title("Açgözlü (Greedy) Çözümün En İyi Değerden Ortalama Yüzde Sapması")
    ax.set_xlabel("Nesne Sayısı (n) [Log Ölçek]")
    ax.set_ylabel("Ortalama Yüzde Sapma (%)")
    ax.set_xscale("log")
    ax.grid(True, which="both", linestyle="--", alpha=0.4)
    ax.legend()

    fig.tight_layout()
    fig.savefig(cikti_klasoru / "greedy_deviation.png", dpi=200)
    plt.close(fig)


def _oran_tablosu_yaz(
    ortalamalar: dict[tuple[str, int, int, str], dict[str, float]],
    tablo_yolu: Path,
) -> None:
    satirlar: list[str] = [
        "# Kuramsal Fonksiyonlara Oran Tabloları",
        "",
        "Her değer 5 tekrarın ortalamasıdır. Bir algoritmanın çalışma süresi $T(n) \\in \\Theta(f(n))$ ise "
        "$T(n) / f(n)$ oranı girdi büyüdükçe dar bir sabit aralığa yaklaşır.",
        "",
    ]

    bolumler = [
        ("Kaba Kuvvet (Brute Force) — $T(\\text{ns}) / 2^n$", "brute_force", "2^n", lambda n, w: 2**n),
        ("Açgözlü (Greedy) — $T(\\text{ns}) / (n \\log_2 n)$", "greedy", "n log2 n", lambda n, w: n * math.log2(n)),
        ("DP Bottom-Up — $T(\\text{ns}) / (n \\cdot W)$", "dp_bottom_up", "nW", lambda n, w: n * w),
        ("DP Top-Down — $T(\\text{ns}) / (n \\cdot W)$", "dp_top_down", "nW", lambda n, w: n * w),
    ]

    for baslik, algo, f_adi, f_hesap in bolumler:
        satirlar.append(f"## {baslik}")
        satirlar.append("")
        satirlar.append(f"| Veri Türü | n | W | Ort. Süre (ms) | {f_adi} | Süre (ns) / ({f_adi}) |")
        satirlar.append("|---|---:|---:|---:|---:|---:|")

        kayitlar = sorted(
            (vt, n, w, deger)
            for (vt, n, w, a), deger in ortalamalar.items()
            if a == algo and ((n, w) in ANA_KOSULLAR or n == 250)
        )
        for vt, n, w, deger in kayitlar:
            f_deger = f_hesap(n, w)
            oran = deger["runtime_ns"] / f_deger if f_deger > 0 else 0.0
            satirlar.append(
                f"| {vt} | {n} | {w} | {deger['runtime_ms']:.4f} | {f_deger:,.1f} | {oran:.2f} |"
            )
        satirlar.append("")

    tablo_yolu.write_text("\n".join(satirlar), encoding="utf-8")


def plot_results(input_path: Path, output_dir: Path) -> None:
    """Ölçüm CSV dosyasını okur, grafikleri ve kuramsal oran tablolarını üretir."""
    output_dir.mkdir(parents=True, exist_ok=True)
    ortalamalar = _csv_oku_ve_ortala(input_path)

    _sure_grafikleri_ciz(ortalamalar, output_dir)
    _sozde_polinom_grafigi_ciz(ortalamalar, output_dir)
    _sapma_grafigi_ciz(ortalamalar, output_dir)

    tablo_yolu = input_path.parent / "ratio_tables.md"
    _oran_tablosu_yaz(ortalamalar, tablo_yolu)

    print(f"Grafikler oluşturuldu: {output_dir}")
    print(f"Kuramsal oran tabloları oluşturuldu: {tablo_yolu}")


if __name__ == "__main__":
    plot_results(Path("results/benchmark_results.csv"), Path("results/graphs"))

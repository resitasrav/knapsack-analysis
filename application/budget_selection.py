"""Bütçe kısıtlı robotik komponent seçimi uygulaması (0/1 Sırt Çantası)."""

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path

from algorithms import dp_bottom_up, greedy
from models.item import Item
from models.result import Result
from utils.metrics import greedy_deviation_percent, measure_runtime


@dataclass(frozen=True)
class Component:
    """CSV dosyasındaki tek bir robotik komponent kaydı."""

    item_id: int
    code: str
    name: str
    price_try: int
    benefit_score: int
    source_url: str
    price_date: str


def load_components(path: Path) -> list[Component]:
    """Komponent CSV dosyasını okur ve temel veri geçerliliğini denetler."""
    bilesenler: list[Component] = []
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for indeks, satir in enumerate(csv.DictReader(f), start=1):
            bilesen = Component(
                item_id=indeks,
                code=satir["id"].strip(),
                name=satir["name"].strip(),
                price_try=int(satir["price_try"]),
                benefit_score=int(satir["benefit_score"]),
                source_url=satir["source_url"].strip(),
                price_date=satir["price_date"].strip(),
            )
            bilesenler.append(bilesen)

    kodlar = {b.code for b in bilesenler}
    if len(kodlar) != len(bilesenler):
        raise ValueError("CSV içinde yinelenen komponent kodu var.")
    if any(b.price_try <= 0 or not (1 <= b.benefit_score <= 100) for b in bilesenler):
        raise ValueError("Geçersiz fiyat veya fayda puanı (1–100) tespit edildi.")

    return bilesenler


def compare_selections(
    components_path: Path, budget_try: int
) -> tuple[Result, Result]:
    """Komponent CSV yolunu ve tamsayı TL bütçeyi alır.

    Projenin doğrulanmış `greedy` ve `dp_bottom_up` çözücülerini aynı bütçede
    çalıştırıp sırasıyla `(greedy_sonuc, optimal_sonuc)` döndürür.
    """
    if budget_try < 0:
        raise ValueError("Bütçe negatif olamaz.")

    bilesenler = load_components(components_path)
    nesneler = [
        Item(id=b.item_id, weight=b.price_try, value=b.benefit_score)
        for b in bilesenler
    ]

    greedy_sonuc = greedy.solve(nesneler, budget_try)
    optimal_sonuc = dp_bottom_up.solve(nesneler, budget_try)
    return greedy_sonuc, optimal_sonuc


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Bütçe kısıtlı robotik komponent seçimi (Greedy vs DP Bottom-Up)"
    )
    parser.add_argument("--budget", type=int, default=127218, help="Bütçe (TL)")
    parser.add_argument(
        "--csv",
        type=Path,
        default=Path(__file__).with_name("components.csv"),
        help="Komponent CSV dosyası yolu",
    )
    args = parser.parse_args()

    if args.budget < 0:
        parser.error("Bütçe negatif olamaz.")

    bilesenler = load_components(args.csv)
    bilesen_map = {b.item_id: b for b in bilesenler}
    nesneler = [
        Item(id=b.item_id, weight=b.price_try, value=b.benefit_score)
        for b in bilesenler
    ]

    toplam_katalog = sum(b.price_try for b in bilesenler)
    print(
        f"Ürün sayısı: {len(bilesenler)} | Katalog toplamı: {toplam_katalog:,} TL | "
        f"Bütçe: {args.budget:,} TL"
    )

    greedy_sonuc, greedy_ns = measure_runtime(greedy.solve, nesneler, args.budget)
    dp_sonuc, dp_ns = measure_runtime(dp_bottom_up.solve, nesneler, args.budget)

    for baslik, sonuc, sure_ns in [
        ("Greedy (Açgözlü)", greedy_sonuc, greedy_ns),
        ("DP Bottom-Up (En İyi)", dp_sonuc, dp_ns),
    ]:
        assert sonuc.total_weight <= args.budget
        assert len({x.id for x in sonuc.selected_items}) == len(sonuc.selected_items)
        kalan = args.budget - sonuc.total_weight
        print(
            f"\n{baslik}: {len(sonuc.selected_items)} ürün | "
            f"Harcanan: {sonuc.total_weight:,} TL (Kalan: {kalan:,} TL) | "
            f"Toplam Fayda: {sonuc.total_value} | Süre: {sure_ns / 1_000_000:.3f} ms"
        )

    assert dp_sonuc.total_value >= greedy_sonuc.total_value
    sapma = greedy_deviation_percent(dp_sonuc.total_value, greedy_sonuc.total_value)
    fark = dp_sonuc.total_value - greedy_sonuc.total_value

    greedy_idler = {x.id for x in greedy_sonuc.selected_items}
    dp_idler = {x.id for x in dp_sonuc.selected_items}
    sadece_greedy = [bilesen_map[i] for i in sorted(greedy_idler - dp_idler)]
    sadece_dp = [bilesen_map[i] for i in sorted(dp_idler - greedy_idler)]
    secilmeyen_dp = [b for b in bilesenler if b.item_id not in dp_idler]

    print("\n--- KARŞILAŞTIRMA ÖZETİ ---")
    print(f"DP fayda kazancı      : +{fark} puan")
    print(f"Greedy yüzde sapması  : %{sapma:.2f}")

    print("\nSadece Greedy'nin seçtiği (DP'nin bıraktığı):")
    for b in sadece_greedy:
        print(f"  - {b.code}: {b.name} ({b.price_try:,} TL, fayda={b.benefit_score})")

    print("\nSadece DP'nin seçtiği (Greedy'nin alamadığı):")
    for b in sadece_dp:
        print(f"  + {b.code}: {b.name} ({b.price_try:,} TL, fayda={b.benefit_score})")

    print("\nDP çözümünde bütçe dışı kalan ürünler:")
    for b in secilmeyen_dp:
        print(f"  x {b.code}: {b.name} ({b.price_try:,} TL, fayda={b.benefit_score})")


if __name__ == "__main__":
    main()

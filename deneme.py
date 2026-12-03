"""Algoritmaları kendi el örneklerinle deneyip karşılaştırmak için test dosyası.

Aşağıdaki `SENARYOLAR` listesini istediğin gibi düzenleyebilir, yeni senaryo
ekleyebilirsin. Dosyayı çalıştırmak için `test_calistir.bat` dosyasına çift
tıkla veya terminalden `.\\test_calistir.bat` yaz.
"""

import time

from algorithms import backtracking, brute_force, dp_bottom_up, dp_top_down, greedy
from models.item import Item

# ---------------------------------------------------------------------------
# KENDİ DENEMELERİNİ BURADAN DÜZENLE
# Item(id, weight, value) -> (kimlik, ağırlık, değer)
# ---------------------------------------------------------------------------
SENARYOLAR = [
    {
        "ad": "El Örneği 1 (Küçük Klasik)",
        "kapasite": 5,
        "nesneler": [
            Item(1, weight=2, value=6),
            Item(2, weight=3, value=10),
            Item(3, weight=4, value=12),
        ],
    },
    {
        "ad": "Karşı Örnek (Greedy En İyiyi Kaçırır)",
        "kapasite": 10,
        "nesneler": [
            Item(1, weight=6, value=60),
            Item(2, weight=5, value=45),
            Item(3, weight=5, value=45),
        ],
    },
    {
        "ad": "Kendi Deneme Alanın (Burayı Değiştir!)",
        "kapasite": 15,
        "nesneler": [
            Item(1, weight=4, value=10),
            Item(2, weight=5, value=14),
            Item(3, weight=7, value=20),
            Item(4, weight=3, value=8),
            Item(5, weight=6, value=17),
        ],
    },
]

COZUCULER = [
    ("Brute Force", brute_force.solve),
    ("Greedy", greedy.solve),
    ("Backtracking", backtracking.solve),
    ("DP Top-Down", dp_top_down.solve),
    ("DP Bottom-Up", dp_bottom_up.solve),
]


def sonucu_dogrula(sonuc, kapasite: int) -> str:
    agirlik_toplam = sum(x.weight for x in sonuc.selected_items)
    deger_toplam = sum(x.value for x in sonuc.selected_items)
    tekil_mi = len({x.id for x in sonuc.selected_items}) == len(sonuc.selected_items)

    if sonuc.total_weight > kapasite:
        return "HATA: Kapasite aşıldı!"
    if agirlik_toplam != sonuc.total_weight or deger_toplam != sonuc.total_value:
        return "HATA: Toplam uyuşmuyor!"
    if not tekil_mi:
        return "HATA: Aynı nesne birden fazla seçilmiş!"
    return "Geçerli"


def main() -> None:
    for senaryo in SENARYOLAR:
        ad = senaryo["ad"]
        kapasite = senaryo["kapasite"]
        nesneler = senaryo["nesneler"]

        print("=" * 78)
        print(f"SENARYO: {ad}  |  Kapasite W = {kapasite}  |  Nesne Sayısı n = {len(nesneler)}")
        print("-" * 78)
        for item in nesneler:
            oran = item.value / item.weight
            print(f"  Item(id={item.id}, ağırlık={item.weight}, değer={item.value}, oran={oran:.2f})")
        print("-" * 78)
        print(f"{'Algoritma':<15} {'Değer':>8} {'Ağırlık':>9} {'Süre (ms)':>11}  {'Durum':<10} Seçilen ID'ler")
        print("-" * 78)

        for isim, solver in COZUCULER:
            if isim == "Brute Force" and len(nesneler) > 22:
                print(f"{isim:<15} {'(atlandı - n > 22)'}")
                continue
            try:
                t0 = time.perf_counter()
                sonuc = solver(nesneler, kapasite)
                sure_ms = (time.perf_counter() - t0) * 1000
                durum = sonucu_dogrula(sonuc, kapasite)
                idler = [x.id for x in sonuc.selected_items]
                print(
                    f"{isim:<15} {sonuc.total_value:>8} {sonuc.total_weight:>9} "
                    f"{sure_ms:>11.4f}  {durum:<10} {idler}"
                )
            except NotImplementedError:
                print(f"{isim:<15} {'(henüz yazılmadı)'}")
        print()


if __name__ == "__main__":
    main()

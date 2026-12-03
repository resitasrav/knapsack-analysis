"""0/1 sırt çantası problemi için budamalı geri izleme (backtracking) çözümü."""

from models.item import Item
from models.result import Result


def solve(items: list[Item], capacity: int) -> Result:
    """Nesneleri ve kapasiteyi alır, en iyi geçerli seçimi döndürür.

    `items` benzersiz kimlikli nesneleri, `capacity` negatif olmayan
    tamsayı çanta kapasitesini belirtir. Kapasite ve kesirli sırt çantası
    üst sınır budamaları uygulanır.
    """
    if capacity < 0:
        raise ValueError("Kapasite negatif olamaz.")

    sirali_nesneler = sorted(
        items,
        key=lambda item: item.value / item.weight,
        reverse=True,
    )
    nesne_sayisi = len(sirali_nesneler)

    en_iyi_deger = 0
    en_iyi_agirlik = 0
    en_iyi_nesneler: list[Item] = []
    anlik_nesneler: list[Item] = []

    def ust_sinir_hesapla(index: int, anlik_agirlik: int, anlik_deger: int) -> float:
        toplam = float(anlik_deger)
        kalan = capacity - anlik_agirlik

        for i in range(index, nesne_sayisi):
            nesne = sirali_nesneler[i]
            if nesne.weight <= kalan:
                toplam += nesne.value
                kalan -= nesne.weight
            else:
                toplam += (kalan * nesne.value) / nesne.weight
                break

        return toplam

    def geri_izle(index: int, anlik_agirlik: int, anlik_deger: int) -> None:
        nonlocal en_iyi_deger, en_iyi_agirlik, en_iyi_nesneler

        if anlik_deger > en_iyi_deger:
            en_iyi_deger = anlik_deger
            en_iyi_agirlik = anlik_agirlik
            en_iyi_nesneler = anlik_nesneler.copy()

        if index == nesne_sayisi:
            return

        if ust_sinir_hesapla(index, anlik_agirlik, anlik_deger) <= en_iyi_deger:
            return

        nesne = sirali_nesneler[index]

        # Dal 1: Nesneyi AL (Kapasite budaması)
        if anlik_agirlik + nesne.weight <= capacity:
            anlik_nesneler.append(nesne)
            geri_izle(index + 1, anlik_agirlik + nesne.weight, anlik_deger + nesne.value)
            anlik_nesneler.pop()

        # Dal 2: Nesneyi ALMA
        geri_izle(index + 1, anlik_agirlik, anlik_deger)

    geri_izle(0, 0, 0)

    return Result(
        algorithm="backtracking",
        total_weight=en_iyi_agirlik,
        total_value=en_iyi_deger,
        selected_items=en_iyi_nesneler,
    )

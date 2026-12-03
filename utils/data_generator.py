"""Tekrarlanabilir deney girdileri için veri üretimi."""

import random
from typing import Literal

from models.item import Item


def generate_items(
    n: int,
    data_type: Literal["uncorrelated", "strongly_correlated"],
    *,
    seed: int,
) -> list[Item]:
    """`n` nesneyi istenen dağılım ve rastgelelik tohumu ile üretir.

    `data_type` ilişkisiz (`uncorrelated`) veya güçlü ilişkili
    (`strongly_correlated`) girdi türünü seçer. `seed` aynı parametrelerle
    üretilen nesne listesini tekrarlanabilir kılar.
    """
    if n < 0:
        raise ValueError("Nesne sayısı negatif olamaz.")

    if data_type not in ("uncorrelated", "strongly_correlated"):
        raise ValueError(f"Geçersiz veri türü: {data_type}")

    rng = random.Random(seed)
    nesneler: list[Item] = []

    for nesne_id in range(1, n + 1):
        agirlik = rng.randint(1, 100)
        if data_type == "uncorrelated":
            deger = rng.randint(1, 1000)
        else:
            deger = agirlik + 10

        nesneler.append(Item(id=nesne_id, weight=agirlik, value=deger))

    return nesneler

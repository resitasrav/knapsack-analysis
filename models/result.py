"""0/1 sırt çantası algoritmalarının ortak sonuç modeli."""

from dataclasses import dataclass

from models.item import Item


@dataclass
class Result:
    """Algoritmanın adını, seçim listesini ve seçimin toplamlarını taşır."""

    algorithm: str
    total_weight: int
    total_value: int
    selected_items: list[Item]

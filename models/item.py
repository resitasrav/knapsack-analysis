"""0/1 sırt çantası problemindeki nesne modeli."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    """Benzersiz tamsayı kimliği, pozitif ağırlığı ve tamsayı değeri olan nesne."""

    id: int
    weight: int
    value: int

"""Cartão de inconsistência, o formato comum de saída dos verificadores."""
from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass, field

CATEGORIES = {
    "E1": "Final inalcançável",
    "E2": "Beco sem saída",
    "E3": "Ciclo sem saída",
    "E4": "Flag nunca checada",
    "E5": "Flag checada sem definição",
    "E6": "Personagem morto reaparece",
    "E7": "Viajou e nunca voltou",
    "E8": "Quebra de continuidade emocional",
    "E9": "Convergência inconsistente",
    "E10": "Objeto usado sem ter sido obtido",
}
STRUCTURAL = ["E1", "E2", "E3", "E4", "E5"]
STATE = ["E6", "E7", "E8", "E9", "E10"]


@dataclass
class Alert:
    category: str
    node: str
    message: str
    subject: str = ""
    path: list[str] = field(default_factory=list)
    evidence: list[str] = field(default_factory=list)
    dismissed: bool = False
    id: str = ""

    def __post_init__(self):
        if not self.id:
            key = f"{self.category}|{self.node}|{self.subject}"
            self.id = hashlib.sha1(key.encode()).hexdigest()[:10]

    def to_dict(self) -> dict:
        return asdict(self)

from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita : str

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

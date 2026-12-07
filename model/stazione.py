from dataclasses import dataclass


@dataclass
class Stazione:
    id: int
    nome: str
    localita : str

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __repr__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"

    def __eq__(self, other):
        if not isinstance(other, Stazione):
            return NotImplemented
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)

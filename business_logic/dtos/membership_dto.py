from dataclasses import dataclass


@dataclass
class MembershipDTO:
    id: int
    type: str
    price: float
    duration_days: int
    is_network: bool

    def __str__(self):
        network_str = " (Мережевий)" if self.is_network else ""
        return f"{self.type}{network_str} - {self.price} грн, {self.duration_days} днів"


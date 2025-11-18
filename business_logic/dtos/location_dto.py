from dataclasses import dataclass


@dataclass
class LocationDTO:
    id: int
    name: str
    address: str
    city: str

    def __str__(self):
        return f"{self.name} - {self.address}, {self.city}"


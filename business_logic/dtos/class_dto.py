from dataclasses import dataclass


@dataclass
class ClassDTO:
    id: int
    name: str
    instructor: str
    capacity: int
    location_id: int

    def __str__(self):
        return f"{self.name} (Інструктор: {self.instructor}, Місць: {self.capacity})"


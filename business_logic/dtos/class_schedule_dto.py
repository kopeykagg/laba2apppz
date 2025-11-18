from dataclasses import dataclass


@dataclass
class ClassScheduleDTO:
    id: int
    class_id: int
    class_name: str
    location_id: int
    location_name: str
    start_time: str
    end_time: str
    day_of_week: int
    registered_count: int
    capacity: int

    def __str__(self):
        days = ["Понеділок", "Вівторок", "Середа", "Четвер", "П'ятниця", "Субота", "Неділя"]
        day_name = days[self.day_of_week] if 0 <= self.day_of_week < 7 else "Невідомо"
        free_spots = self.capacity - self.registered_count
        return (f"{day_name}, {self.start_time}-{self.end_time} | "
                f"{self.class_name} | {self.location_name} | "
                f"Вільних місць: {free_spots}/{self.capacity}")


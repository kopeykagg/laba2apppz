from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class MembershipCardDTO:
    id: int
    membership_id: int
    membership_type: str
    is_network: bool
    location_id: Optional[int]
    purchase_date: datetime
    expiry_date: datetime
    is_active: bool

    def __str__(self):
        status = "Активна" if self.is_active else "Неактивна"
        return f"Картка #{self.id} - {self.membership_type} ({status}, до {self.expiry_date.date()})"


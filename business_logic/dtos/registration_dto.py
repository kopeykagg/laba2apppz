from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class RegistrationDTO:
    id: Optional[int] = None
    class_schedule_id: int = 0
    membership_card_id: Optional[int] = None
    registration_date: datetime = field(default_factory=datetime.now)
    is_one_time: bool = False
    payment_amount: float = 0.0

    def __str__(self):
        if self.is_one_time:
            return f"Реєстрація #{self.id} - разова оплата {self.payment_amount} грн"
        else:
            return f"Реєстрація #{self.id} - з абонементом (картка #{self.membership_card_id})"


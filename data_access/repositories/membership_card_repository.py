from typing import List
from sqlalchemy.orm import Session
from data_access.entities import MembershipCard
from data_access.repositories.base_repository import Repository


class MembershipCardRepository(Repository[MembershipCard]):
    def __init__(self, session: Session):
        super().__init__(session, MembershipCard)
        self._session = session

    def get_active_cards(self) -> List[MembershipCard]:
        from datetime import datetime
        return self._session.query(MembershipCard).filter(
            MembershipCard.is_active == True,
            MembershipCard.expiry_date >= datetime.now()
        ).all()


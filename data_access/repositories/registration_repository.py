from typing import List
from sqlalchemy.orm import Session
from data_access.entities import Registration
from data_access.repositories.base_repository import Repository


class RegistrationRepository(Repository[Registration]):
    def __init__(self, session: Session):
        super().__init__(session, Registration)
        self._session = session

    def get_by_schedule(self, schedule_id: int) -> List[Registration]:
        return self._session.query(Registration).filter_by(class_schedule_id=schedule_id).all()


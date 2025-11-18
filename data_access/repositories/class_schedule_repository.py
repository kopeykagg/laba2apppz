from typing import List
from sqlalchemy.orm import Session
from data_access.entities import ClassSchedule
from data_access.repositories.base_repository import Repository


class ClassScheduleRepository(Repository[ClassSchedule]):
    def __init__(self, session: Session):
        super().__init__(session, ClassSchedule)
        self._session = session

    def get_by_location(self, location_id: int) -> List[ClassSchedule]:
        return self._session.query(ClassSchedule).filter_by(location_id=location_id).all()

    def get_by_class(self, class_id: int) -> List[ClassSchedule]:
        return self._session.query(ClassSchedule).filter_by(class_id=class_id).all()


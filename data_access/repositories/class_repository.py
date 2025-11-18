from typing import List
from sqlalchemy.orm import Session
from data_access.entities import Class
from data_access.repositories.base_repository import Repository


class ClassRepository(Repository[Class]):
    def __init__(self, session: Session):
        super().__init__(session, Class)
        self._session = session

    def get_by_location(self, location_id: int) -> List[Class]:
        return self._session.query(Class).filter_by(location_id=location_id).all()


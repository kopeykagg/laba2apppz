from typing import List, Optional
from sqlalchemy.orm import Session
from data_access.entities import Location
from data_access.repositories.base_repository import Repository


class LocationRepository(Repository[Location]):
    def __init__(self, session: Session):
        super().__init__(session, Location)
        self._session = session

    def get_by_city(self, city: str) -> List[Location]:
        return self._session.query(Location).filter_by(city=city).all()


from typing import List, Optional
from data_access.unit_of_work import IUnitOfWork
from business_logic.dtos.location_dto import LocationDTO
from business_logic.mapper import Mapper


class LocationService:
    def __init__(self, unit_of_work: IUnitOfWork):
        self._unit_of_work = unit_of_work
        self._mapper = Mapper()

    def get_all_locations(self) -> List[LocationDTO]:
        locations = self._unit_of_work.locations.get_all()
        return [self._mapper.location_to_dto(loc) for loc in locations]

    def get_location_by_id(self, location_id: int) -> Optional[LocationDTO]:
        location = self._unit_of_work.locations.get_by_id(location_id)
        if location:
            return self._mapper.location_to_dto(location)
        return None

    def get_locations_by_city(self, city: str) -> List[LocationDTO]:
        locations = self._unit_of_work.locations.get_by_city(city)
        return [self._mapper.location_to_dto(loc) for loc in locations]


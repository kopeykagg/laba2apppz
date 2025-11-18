from typing import Generic, TypeVar, List, Optional, Type
from sqlalchemy.orm import Session
from data_access.entities import BaseEntity

T = TypeVar('T', bound=BaseEntity)


class IRepository(Generic[T]):
    def get_by_id(self, id: int) -> Optional[T]:
        raise NotImplementedError

    def get_all(self) -> List[T]:
        raise NotImplementedError

    def add(self, entity: T) -> None:
        raise NotImplementedError

    def update(self, entity: T) -> None:
        raise NotImplementedError

    def delete(self, id: int) -> None:
        raise NotImplementedError


class Repository(IRepository[T]):
    def __init__(self, session: Session, entity_class: Type[T]):
        self._session = session
        self._entity_class = entity_class

    def get_by_id(self, id: int) -> Optional[T]:
        return self._session.query(self._entity_class).filter_by(id=id).first()

    def get_all(self) -> List[T]:
        return self._session.query(self._entity_class).all()

    def add(self, entity: T) -> None:
        self._session.add(entity)

    def update(self, entity: T) -> None:
        self._session.merge(entity)

    def delete(self, id: int) -> None:
        entity = self.get_by_id(id)
        if entity:
            self._session.delete(entity)


from abc import ABC, abstractmethod
from sqlalchemy.orm import Session
from database import get_session
from data_access.repositories.location_repository import LocationRepository
from data_access.repositories.membership_repository import MembershipRepository
from data_access.repositories.class_repository import ClassRepository
from data_access.repositories.membership_card_repository import MembershipCardRepository
from data_access.repositories.class_schedule_repository import ClassScheduleRepository
from data_access.repositories.registration_repository import RegistrationRepository


class IUnitOfWork(ABC):
    @property
    @abstractmethod
    def locations(self):
        pass

    @property
    @abstractmethod
    def memberships(self):
        pass

    @property
    @abstractmethod
    def classes(self):
        pass

    @property
    @abstractmethod
    def membership_cards(self):
        pass

    @property
    @abstractmethod
    def class_schedules(self):
        pass

    @property
    @abstractmethod
    def registrations(self):
        pass

    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def rollback(self):
        pass

    @abstractmethod
    def __enter__(self):
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


class UnitOfWork(IUnitOfWork):
    def __init__(self, session: Session = None):
        self._session = session or get_session()
        self._locations = None
        self._memberships = None
        self._classes = None
        self._membership_cards = None
        self._class_schedules = None
        self._registrations = None

    @property
    def locations(self) -> LocationRepository:
        if self._locations is None:
            self._locations = LocationRepository(self._session)
        return self._locations

    @property
    def memberships(self) -> MembershipRepository:
        if self._memberships is None:
            self._memberships = MembershipRepository(self._session)
        return self._memberships

    @property
    def classes(self) -> ClassRepository:
        if self._classes is None:
            self._classes = ClassRepository(self._session)
        return self._classes

    @property
    def membership_cards(self) -> MembershipCardRepository:
        if self._membership_cards is None:
            self._membership_cards = MembershipCardRepository(self._session)
        return self._membership_cards

    @property
    def class_schedules(self) -> ClassScheduleRepository:
        if self._class_schedules is None:
            self._class_schedules = ClassScheduleRepository(self._session)
        return self._class_schedules

    @property
    def registrations(self) -> RegistrationRepository:
        if self._registrations is None:
            self._registrations = RegistrationRepository(self._session)
        return self._registrations

    def commit(self):
        self._session.commit()

    def rollback(self):
        self._session.rollback()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
        self._session.close()


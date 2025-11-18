from typing import List, Optional
from datetime import datetime
from data_access.unit_of_work import IUnitOfWork
from business_logic.dtos.class_dto import ClassDTO
from business_logic.dtos.class_schedule_dto import ClassScheduleDTO
from business_logic.dtos.registration_dto import RegistrationDTO
from business_logic.dtos.membership_card_dto import MembershipCardDTO
from business_logic.exceptions import (
    EntityNotFoundError, CapacityExceededError, MembershipExpiredError,
    InvalidLocationError, ValidationError, ScheduleConflictError
)
from business_logic.mapper import Mapper


class ClassService:
    def __init__(self, unit_of_work: IUnitOfWork):
        self._unit_of_work = unit_of_work
        self._mapper = Mapper()

    def get_classes_by_location(self, location_id: int) -> List[ClassDTO]:
        classes = self._unit_of_work.classes.get_by_location(location_id)
        return [self._mapper.class_to_dto(c) for c in classes]

    def get_all_classes(self) -> List[ClassDTO]:
        classes = self._unit_of_work.classes.get_all()
        return [self._mapper.class_to_dto(c) for c in classes]

    def get_schedule_by_location(self, location_id: int) -> List[ClassScheduleDTO]:
        schedules = self._unit_of_work.class_schedules.get_by_location(location_id)
        result = []

        for schedule in schedules:
            registrations = self._unit_of_work.registrations.get_by_schedule(schedule.id)
            registered_count = len(registrations)
            dto = self._mapper.class_schedule_to_dto(schedule, registered_count)
            result.append(dto)

        return result

    def get_all_schedules(self) -> List[ClassScheduleDTO]:
        schedules = self._unit_of_work.class_schedules.get_all()
        result = []

        for schedule in schedules:
            registrations = self._unit_of_work.registrations.get_by_schedule(schedule.id)
            registered_count = len(registrations)
            dto = self._mapper.class_schedule_to_dto(schedule, registered_count)
            result.append(dto)

        return result

    def get_schedule_by_id(self, schedule_id: int) -> Optional[ClassScheduleDTO]:
        schedule = self._unit_of_work.class_schedules.get_by_id(schedule_id)
        if schedule:
            registrations = self._unit_of_work.registrations.get_by_schedule(schedule_id)
            registered_count = len(registrations)
            return self._mapper.class_schedule_to_dto(schedule, registered_count)
        return None

    def _validate_card(self, card_dto: MembershipCardDTO) -> None:
        if not card_dto.is_active:
            raise ValidationError("Абонементна картка неактивна")

        if card_dto.expiry_date < datetime.now():
            raise MembershipExpiredError("Абонементна картка протермінована")

    def _check_location_access(self, card_dto: MembershipCardDTO, schedule_dto: ClassScheduleDTO) -> None:
        if card_dto.location_id is None:
            raise InvalidLocationError("Абонемент не прив'язаний до локації")

        if card_dto.is_network:
            card_location = self._unit_of_work.locations.get_by_id(card_dto.location_id)
            schedule_location = self._unit_of_work.locations.get_by_id(schedule_dto.location_id)

            if not card_location or not schedule_location:
                raise EntityNotFoundError("Локація не знайдена")

            if card_location.city != schedule_location.city:
                raise InvalidLocationError(
                    f"Мережевий абонемент дійсний тільки для міста {card_location.city}, "
                    f"а заняття проходить у місті {schedule_location.city}"
                )
            return

        if card_dto.location_id != schedule_dto.location_id:
            raise InvalidLocationError(
                f"Абонемент дійсний тільки для локації #{card_dto.location_id}, "
                f"а заняття проходить у локації #{schedule_dto.location_id}"
            )

    def _check_capacity(self, schedule_dto: ClassScheduleDTO) -> None:
        if schedule_dto.registered_count >= schedule_dto.capacity:
            raise CapacityExceededError(
                f"Немає вільних місць на це заняття "
                f"({schedule_dto.registered_count}/{schedule_dto.capacity})"
            )

    def _check_schedule_availability(self, schedule_dto: ClassScheduleDTO, is_one_time: bool) -> None:
        self._check_capacity(schedule_dto)

    def register_for_class(self, schedule_id: int, card_id: Optional[int] = None,
                          is_one_time: bool = False, payment_amount: float = 0.0) -> RegistrationDTO:
        schedule_entity = self._unit_of_work.class_schedules.get_by_id(schedule_id)
        if not schedule_entity:
            raise EntityNotFoundError(f"Розклад з ID {schedule_id} не знайдено")

        registrations = self._unit_of_work.registrations.get_by_schedule(schedule_id)
        registered_count = len(registrations)
        schedule_dto = self._mapper.class_schedule_to_dto(schedule_entity, registered_count)

        self._check_schedule_availability(schedule_dto, is_one_time)

        card_dto = None
        if card_id is not None:
            card_entity = self._unit_of_work.membership_cards.get_by_id(card_id)
            if not card_entity:
                raise EntityNotFoundError(f"Картка з ID {card_id} не знайдена")

            card_dto = self._mapper.membership_card_to_dto(card_entity)

            self._validate_card(card_dto)

            self._check_location_access(card_dto, schedule_dto)

            if is_one_time:
                raise ValidationError("Не можна використовувати абонемент для разової оплати")

        elif not is_one_time:
            raise ValidationError("Потрібно вказати абонемент або вибрати разову оплату")

        registration_dto = RegistrationDTO(
            id=None,
            class_schedule_id=schedule_id,
            membership_card_id=card_id,
            registration_date=datetime.now(),
            is_one_time=is_one_time,
            payment_amount=payment_amount if is_one_time else 0.0
        )

        registration_entity = self._mapper.registration_dto_to_entity(registration_dto)
        self._unit_of_work.registrations.add(registration_entity)
        self._unit_of_work.commit()

        registration_dto.id = registration_entity.id
        return registration_dto

    def get_registrations_by_schedule(self, schedule_id: int) -> List[RegistrationDTO]:
        registrations = self._unit_of_work.registrations.get_by_schedule(schedule_id)
        return [self._mapper.registration_to_dto(r) for r in registrations]

from datetime import datetime, timedelta
from data_access.entities import (
    Location, Membership, Class, MembershipCard,
    ClassSchedule, Registration
)
from business_logic.dtos import (
    LocationDTO, MembershipDTO, ClassDTO,
    MembershipCardDTO, ClassScheduleDTO, RegistrationDTO
)


class Mapper:
    @staticmethod
    def location_to_dto(location: Location) -> LocationDTO:
        return LocationDTO(
            id=location.id,
            name=location.name,
            address=location.address,
            city=location.city
        )

    @staticmethod
    def membership_to_dto(membership: Membership) -> MembershipDTO:
        return MembershipDTO(
            id=membership.id,
            type=membership.type,
            price=membership.price,
            duration_days=membership.duration_days,
            is_network=membership.is_network
        )

    @staticmethod
    def class_to_dto(class_entity: Class) -> ClassDTO:
        return ClassDTO(
            id=class_entity.id,
            name=class_entity.name,
            instructor=class_entity.instructor,
            capacity=class_entity.capacity,
            location_id=class_entity.location_id
        )

    @staticmethod
    def membership_card_to_dto(card: MembershipCard) -> MembershipCardDTO:
        return MembershipCardDTO(
            id=card.id,
            membership_id=card.membership_id,
            membership_type=card.membership.type,
            is_network=card.membership.is_network,
            location_id=card.location_id,
            purchase_date=card.purchase_date,
            expiry_date=card.expiry_date,
            is_active=card.is_active
        )

    @staticmethod
    def registration_to_dto(registration: Registration) -> RegistrationDTO:
        return RegistrationDTO(
            id=registration.id,
            class_schedule_id=registration.class_schedule_id,
            membership_card_id=registration.membership_card_id,
            registration_date=registration.registration_date,
            is_one_time=registration.is_one_time,
            payment_amount=registration.payment_amount
        )

    @staticmethod
    def class_schedule_to_dto(schedule: ClassSchedule, registered_count: int = 0) -> ClassScheduleDTO:
        return ClassScheduleDTO(
            id=schedule.id,
            class_id=schedule.class_id,
            class_name=schedule.class_entity.name,
            location_id=schedule.location_id,
            location_name=schedule.location.name,
            start_time=schedule.start_time,
            end_time=schedule.end_time,
            day_of_week=schedule.day_of_week,
            registered_count=registered_count,
            capacity=schedule.class_entity.capacity
        )

    @staticmethod
    def membership_card_dto_to_entity(dto: MembershipCardDTO, membership: Membership) -> MembershipCard:
        card = MembershipCard(
            membership_id=dto.membership_id,
            location_id=dto.location_id,
            purchase_date=dto.purchase_date,
            expiry_date=dto.expiry_date,
            is_active=dto.is_active
        )
        if dto.id and dto.id > 0:
            card.id = dto.id
        return card

    @staticmethod
    def registration_dto_to_entity(dto: RegistrationDTO) -> Registration:
        registration = Registration(
            class_schedule_id=dto.class_schedule_id,
            membership_card_id=dto.membership_card_id,
            registration_date=dto.registration_date,
            is_one_time=dto.is_one_time,
            payment_amount=dto.payment_amount
        )
        if dto.id and dto.id > 0:
            registration.id = dto.id
        return registration


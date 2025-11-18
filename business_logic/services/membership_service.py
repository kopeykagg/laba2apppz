from typing import List, Optional
from datetime import datetime, timedelta
from data_access.unit_of_work import IUnitOfWork
from business_logic.dtos.membership_dto import MembershipDTO
from business_logic.dtos.membership_card_dto import MembershipCardDTO
from business_logic.exceptions import EntityNotFoundError, ValidationError
from business_logic.mapper import Mapper


class MembershipService:
    def __init__(self, unit_of_work: IUnitOfWork):
        self._unit_of_work = unit_of_work
        self._mapper = Mapper()

    def get_all_memberships(self) -> List[MembershipDTO]:
        memberships = self._unit_of_work.memberships.get_all()
        return [self._mapper.membership_to_dto(m) for m in memberships]

    def get_membership_by_id(self, membership_id: int) -> Optional[MembershipDTO]:
        membership = self._unit_of_work.memberships.get_by_id(membership_id)
        if membership:
            return self._mapper.membership_to_dto(membership)
        return None

    def purchase_membership(self, membership_id: int, location_id: Optional[int] = None) -> MembershipCardDTO:
        membership_entity = self._unit_of_work.memberships.get_by_id(membership_id)
        if not membership_entity:
            raise EntityNotFoundError(f"Абонемент з ID {membership_id} не знайдено")

        membership_dto = self._mapper.membership_to_dto(membership_entity)

        if not membership_dto.is_network and location_id is None:
            raise ValidationError("Для не-мережевого абонементу потрібно вказати локацію")

        if membership_dto.is_network and location_id is None:
            raise ValidationError("Для мережевого абонементу потрібно вказати локацію покупки")

        location = self._unit_of_work.locations.get_by_id(location_id)
        if not location:
            raise EntityNotFoundError(f"Локація з ID {location_id} не знайдена")

        purchase_date = datetime.now()
        expiry_date = purchase_date + timedelta(days=membership_dto.duration_days)

        card_dto = MembershipCardDTO(
            id=0,
            membership_id=membership_id,
            membership_type=membership_dto.type,
            is_network=membership_dto.is_network,
            location_id=location_id,
            purchase_date=purchase_date,
            expiry_date=expiry_date,
            is_active=True
        )

        card_entity = self._mapper.membership_card_dto_to_entity(card_dto, membership_entity)
        self._unit_of_work.membership_cards.add(card_entity)
        self._unit_of_work.commit()

        card_dto.id = card_entity.id
        return card_dto

    def get_active_cards(self) -> List[MembershipCardDTO]:
        cards = self._unit_of_work.membership_cards.get_active_cards()
        return [self._mapper.membership_card_to_dto(card) for card in cards]

    def get_card_by_id(self, card_id: int) -> Optional[MembershipCardDTO]:
        card = self._unit_of_work.membership_cards.get_by_id(card_id)
        if card:
            return self._mapper.membership_card_to_dto(card)
        return None

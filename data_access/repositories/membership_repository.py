from sqlalchemy.orm import Session
from data_access.entities import Membership
from data_access.repositories.base_repository import Repository


class MembershipRepository(Repository[Membership]):
    def __init__(self, session: Session):
        super().__init__(session, Membership)


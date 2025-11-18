from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timedelta
from database import Base


class BaseEntity(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True, autoincrement=True)


class Location(BaseEntity):
    __tablename__ = 'locations'

    name = Column(String(100), nullable=False)
    address = Column(String(200), nullable=False)
    city = Column(String(100), nullable=False)

    classes = relationship("Class", back_populates="location")
    schedules = relationship("ClassSchedule", back_populates="location")

    def __repr__(self):
        return f"<Location(id={self.id}, name='{self.name}', city='{self.city}')>"


class Membership(BaseEntity):
    __tablename__ = 'memberships'

    type = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    duration_days = Column(Integer, nullable=False)
    is_network = Column(Boolean, default=False)

    cards = relationship("MembershipCard", back_populates="membership")

    def __repr__(self):
        return f"<Membership(id={self.id}, type='{self.type}', price={self.price})>"


class Class(BaseEntity):
    __tablename__ = 'classes'

    name = Column(String(100), nullable=False)
    instructor = Column(String(100), nullable=False)
    capacity = Column(Integer, nullable=False)
    location_id = Column(Integer, ForeignKey('locations.id'), nullable=False)

    location = relationship("Location", back_populates="classes")
    schedules = relationship("ClassSchedule", back_populates="class_entity")

    def __repr__(self):
        return f"<Class(id={self.id}, name='{self.name}', instructor='{self.instructor}')>"


class MembershipCard(BaseEntity):
    __tablename__ = 'membership_cards'

    membership_id = Column(Integer, ForeignKey('memberships.id'), nullable=False)
    location_id = Column(Integer, ForeignKey('locations.id'), nullable=True)
    purchase_date = Column(DateTime, default=datetime.now, nullable=False)
    expiry_date = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True)

    membership = relationship("Membership", back_populates="cards")
    location = relationship("Location")
    registrations = relationship("Registration", back_populates="membership_card")

    def __repr__(self):
        return f"<MembershipCard(id={self.id}, membership_id={self.membership_id}, active={self.is_active})>"


class ClassSchedule(BaseEntity):
    __tablename__ = 'class_schedules'

    class_id = Column(Integer, ForeignKey('classes.id'), nullable=False)
    location_id = Column(Integer, ForeignKey('locations.id'), nullable=False)
    start_time = Column(String(10), nullable=False)
    end_time = Column(String(10), nullable=False)
    day_of_week = Column(Integer, nullable=False)

    class_entity = relationship("Class", back_populates="schedules")
    location = relationship("Location", back_populates="schedules")
    registrations = relationship("Registration", back_populates="class_schedule")

    def __repr__(self):
        return f"<ClassSchedule(id={self.id}, class_id={self.class_id}, day={self.day_of_week}, time={self.start_time})>"


class Registration(BaseEntity):
    __tablename__ = 'registrations'

    class_schedule_id = Column(Integer, ForeignKey('class_schedules.id'), nullable=False)
    membership_card_id = Column(Integer, ForeignKey('membership_cards.id'), nullable=True)
    registration_date = Column(DateTime, default=datetime.now, nullable=False)
    is_one_time = Column(Boolean, default=False)
    payment_amount = Column(Float, default=0.0)

    class_schedule = relationship("ClassSchedule", back_populates="registrations")
    membership_card = relationship("MembershipCard", back_populates="registrations")

    def __repr__(self):
        return f"<Registration(id={self.id}, schedule_id={self.class_schedule_id}, one_time={self.is_one_time})>"


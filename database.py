from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

DATABASE_URL = "sqlite:///fitness_club.db"
engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = scoped_session(sessionmaker(bind=engine, autocommit=False, autoflush=False))


def init_database():
    from data_access.entities import (
        Location, Membership, Class, MembershipCard,
        ClassSchedule, Registration
    )
    Base.metadata.create_all(bind=engine)


def get_session():
    return SessionLocal()


from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base


class Driver(Base):
    __tablename__ = "drivers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer,nullable=False)
    phone_number = Column(Integer,nullable=False)


class Ride(Base):
    __tablename__ = "rides"
    id = Column(Integer, primary_key=True, index=True)
    pickup = Column(String, nullable=False)
    dropoff = Column(String, nullable=False)
    driver_id = Column(Integer, ForeignKey("drivers.id"), nullable=False)
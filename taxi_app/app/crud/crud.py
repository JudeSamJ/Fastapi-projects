from sqlalchemy.orm import Session
import models.models as models, schemas.schemas as schemas

def create_driver(db: Session, driver: schemas.DriverCreate):
    db_driver = models.Driver(**driver.dict())
    db.add(db_driver)
    db.commit()
    db.refresh(db_driver)
    return db_driver

def get_drivers(db: Session):
    return db.query(models.Driver).all()

def get_driver(db: Session, driver_id: int):
    return db.query(models.Driver).filter(models.Driver.id == driver_id).first()

def update_driver(db: Session, driver_id: int, driver: schemas.DriverUpdate):
    db_driver = get_driver(db, driver_id)
    if not db_driver:
        return None
    for key, value in driver.dict(exclude_unset=True).items():
        setattr(db_driver, key, value)
    db.commit()
    db.refresh(db_driver)
    return db_driver

def delete_driver(db: Session, driver_id: int):
    db_driver = get_driver(db, driver_id)
    if not db_driver:
        return None
    db.delete(db_driver)
    db.commit()
    return db_driver

def create_ride(db: Session, ride: schemas.RideCreate):
    db_ride = models.Ride(**ride.dict())
    db.add(db_ride)
    db.commit()
    db.refresh(db_ride)
    return db_ride

def get_rides(db: Session):
    return db.query(models.Ride).all()

def get_driver_by_id(db: Session, driver_id: int):
    return db.query(models.Driver).filter(models.Driver.id == driver_id).first()

def get_driver_by_phone(db: Session, phone: int):
    return db.query(models.Driver).filter(models.Driver.phone_number == phone).first()

def get_drivers_by_age(db: Session, age: int):
    return db.query(models.Driver).filter(models.Driver.age == age).all()

def count_drivers(db: Session):
    return db.query(models.Driver).count()

def driver_exists(db: Session, driver_id: int):
    return db.query(models.Driver.id).filter(models.Driver.id == driver_id).first() is not None

def get_ride_by_id(db: Session, ride_id: int):
    return db.query(models.Ride).filter(models.Ride.id == ride_id).first()

def get_rides_by_driver(db: Session, driver_id: int):
    return db.query(models.Ride).filter(models.Ride.driver_id == driver_id).all()

def count_rides(db: Session):
    return db.query(models.Ride).count()

def delete_ride(db: Session, ride_id: int):
    ride = get_ride_by_id(db, ride_id)
    if not ride:
        return None
    db.delete(ride)
    db.commit()
    return ride
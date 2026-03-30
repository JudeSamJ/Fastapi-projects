from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import crud.crud as crud, schemas.schemas as schemas

router = APIRouter(prefix="/drivers", tags=["Drivers"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.DriverResponse)
def create(driver: schemas.DriverCreate, db: Session = Depends(get_db)):
    return crud.create_driver(db, driver)

@router.get("/", response_model=list[schemas.DriverResponse])
def read_all(db: Session = Depends(get_db)):
    return crud.get_drivers(db)

@router.put("/{driver_id}", response_model=schemas.DriverResponse)
def update(driver_id: int, driver: schemas.DriverUpdate, db: Session = Depends(get_db)):
    updated = crud.update_driver(db, driver_id, driver)
    if not updated:
        raise HTTPException(404, "Driver not found")
    return updated

@router.delete("/{driver_id}")
def delete(driver_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_driver(db, driver_id)
    if not deleted:
        raise HTTPException(404, "Driver not found")
    return {"message": "Driver deleted"}


@router.get("/{driver_id}", response_model=schemas.DriverResponse)
def get_driver(driver_id: int, db: Session = Depends(get_db)):
    driver = crud.get_driver_by_id(db, driver_id)
    if not driver:
        raise HTTPException(404, "Driver not found")
    return driver

@router.get("/phone/{phone}", response_model=schemas.DriverResponse)
def get_by_phone(phone: int, db: Session = Depends(get_db)):
    driver = crud.get_driver_by_phone(db, phone)
    if not driver:
        raise HTTPException(404, "Driver not found")
    return driver


@router.get("/age/{age}", response_model=list[schemas.DriverResponse])
def get_by_age(age: int, db: Session = Depends(get_db)):
    return crud.get_drivers_by_age(db, age)

@router.get("/stats/count")
def driver_count(db: Session = Depends(get_db)):
    return {"total_drivers": crud.count_drivers(db)}

@router.get("/{driver_id}/exists")
def check_driver(driver_id: int, db: Session = Depends(get_db)):
    return {"exists": crud.driver_exists(db, driver_id)}
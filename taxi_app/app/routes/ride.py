from fastapi import APIRouter, Depends,HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import crud.crud as crud, schemas.schemas as schemas

router = APIRouter(prefix="/rides", tags=["Rides"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.RideResponse)
def create_ride(ride: schemas.RideCreate, db: Session = Depends(get_db)):
    return crud.create_ride(db, ride)

@router.get("/", response_model=list[schemas.RideResponse])
def read_rides(db: Session = Depends(get_db)):
    return crud.get_rides(db)

@router.get("/{ride_id}", response_model=schemas.RideResponse)
def get_ride(ride_id: int, db: Session = Depends(get_db)):
    ride = crud.get_ride_by_id(db, ride_id)
    if not ride:
        raise HTTPException(404, "Ride not found")
    return ride

@router.get("/driver/{driver_id}", response_model=list[schemas.RideResponse])
def rides_by_driver(driver_id: int, db: Session = Depends(get_db)):
    return crud.get_rides_by_driver(db, driver_id)


@router.get("/stats/count")
def ride_count(db: Session = Depends(get_db)):
    return {"total_rides": crud.count_rides(db)}

@router.delete("/{ride_id}")
def remove_ride(ride_id: int, db: Session = Depends(get_db)):
    ride = crud.delete_ride(db, ride_id)
    if not ride:
        raise HTTPException(404, "Ride not found")
    return {"message": "Ride deleted"}


@router.get("/{ride_id}/exists")
def ride_exists(ride_id: int, db: Session = Depends(get_db)):
    exists = crud.get_ride_by_id(db, ride_id) is not None
    return {"exists": exists}

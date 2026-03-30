from pydantic import BaseModel,Field


class DriverBase(BaseModel):
    name: str
    age : int = Field(...)
    phone_number : int 


class DriverCreate(DriverBase):
    pass


class DriverUpdate(BaseModel):
    name: str | None = None


class DriverResponse(DriverBase):
    id: int

    class Config:
        from_attributes = True


class RideBase(BaseModel):
    pickup: str
    dropoff: str
    driver_id: int


class RideCreate(RideBase):
    pass


class RideResponse(RideBase):
    id: int

    class Config:
        from_attributes = True

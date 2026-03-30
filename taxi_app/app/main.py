from fastapi import FastAPI
from database import Base, engine
import routes.driver as driver,routes.ride as ride

app = FastAPI(title="Taxi Driver API")

app.include_router(driver.router)
app.include_router(ride.router)

@app.get("/")
def home():
    return {"message": "Taxi API Running."}
from fastapi import FastAPI,Depends,Path
from database import Base,engine,get_db
from sqlalchemy.orm import Session
from schema import EmployeesCreate
from models import Employees
from typing import List
 
app=FastAPI()
 
Base.metadata.create_all(bind=engine)
   
 
@app.get("/")
def read_root():
    return {"Hello": "World"}
 
 
@app.post('/create',response_model=EmployeesCreate)
def post_user(employee : EmployeesCreate,db : Session = Depends(get_db)) -> Employees:
        new_user = Employees(**employee.model_dump())
        print(new_user)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
 
@app.get('/getEmployees',response_model=List[EmployeesCreate])
def get_employees(db : Session = Depends(get_db))->List[EmployeesCreate]:
      get_user = db.query(Employees).all()
      return get_user


@app.get('/getEmployee/{id}',response_model=EmployeesCreate)
def getEmployeeById(db : Session = Depends(get_db),id = Path(...))->EmployeesCreate:
      fetched_user = db.get(Employees,id)
      return fetched_user
    
@app.put('/updateEmployeeById/{id}',response_model=EmployeesCreate)
def updateEmployeesById(employee:EmployeesCreate,db : Session = Depends(get_db),id=Path(...))->EmployeesCreate:
      update_user = db.get(Employees,id)
      employee_data = employee.model_dump(exclude_unset=True)
      for field,value in employee_data.items():
            setattr(update_user,field,value)
      db.add(update_user)
      db.commit()
      db.refresh(update_user)
      return update_user

@app.delete('/deleteEmployees/{id}')
def deleteEmployees(db : Session = Depends(get_db),id=Path(...)):
      delete_user = db.get(Employees,id)
      db.delete(delete_user)
    


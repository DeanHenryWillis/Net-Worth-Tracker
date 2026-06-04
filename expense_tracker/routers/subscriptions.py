from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import sessionLocal
from datetime import date,timedelta
import crud

router = APIRouter()

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/subscription")
def add_subscription(name:str,amount:float,billing_cycle:int,charge_day:str = str(date.today()),db:Session = Depends(get_db)):
    return crud.add_subscription(db,name,amount,billing_cycle,charge_day)
@router.get("/subscription")
def get_subscription(db:Session = Depends(get_db)):
    return crud.get_subscription(db)
@router.delete("/subscription/{id}")
def remove_subscription(id:int, db: Session=Depends(get_db)):
    return crud.remove_subscription(db,id)
@router.delete("/subscription")
def restart_subscription(db: Session=Depends(get_db)):
    return crud.restart_subscription(db)
@router.put("/subscription/{id}") 
def update_subscription(id:int,name:str,amount:float,billing_cycle:int,charge_day:str= str(date.today()),db:Session = Depends(get_db)):
    return crud.update_subscription(db,id,name,amount,billing_cycle,charge_day)
@router.get("/subscription/year")
def total_year_subscription(db:Session=Depends(get_db)):
    return crud.total_year_subscription(db)
@router.get("/subscription/process")
def process_subscription(db:Session=Depends(get_db)):
    return crud.process_subscription(db)
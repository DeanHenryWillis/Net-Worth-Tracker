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


@router.post("/expenses")
def add_expense(description:str,amount:float,category:str,date_str:str = str(date.today()), db:Session = Depends(get_db)):
    return crud.add_expense(db,description,amount,category,date_str)
@router.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):
    return crud.get_expenses(db)
@router.delete("/expenses/{id}")
def remove_expense(id:int, db: Session=Depends(get_db)):
    return crud.remove_expense(id,db)
@router.delete("/expenses")
def restart_expenses(db: Session=Depends(get_db)):
    return crud.restart_expenses(db)
@router.put("/expenses/{id}") 
def update_expense(id:int,description:str,amount:float,category:str,date_str:str = str(date.today()),db:Session=Depends(get_db)):
    return crud.update_expense(db,id,description,amount,category,date_str)
@router.get("/expenses/summary")
def total(db:Session=Depends(get_db)):
    return crud.total(db)
@router.get("/expenses/today")
def total_today(db:Session=Depends(get_db)):
    return crud.total_today(db)
@router.get("/expenses/month")
def total_current_month(db:Session=Depends(get_db)):
    return crud.total_current_month(db)
@router.get("/expenses/year")
def total_year(db:Session=Depends(get_db)):
    return crud.total_year(db)
@router.get("/expenses/{category}/category")
def total_category(category:str,db:Session=Depends(get_db)):
    return crud.total_category(category,db)
@router.get("/expenses/reacuring")
def reacuring(db:Session=Depends(get_db)):
    return crud.reacuring(db)







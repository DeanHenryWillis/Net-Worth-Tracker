#Net Worth Tracker 
# manually enter assets (savings, investments, car) and liabilities (loans, credit cards), 
# track how it changes over month.

# Expense_Tracker/
# main.py          FastAPI app + routes
# models.py        SQLAlchemy models
# schemas.py       Pydantic schemas (validation)
# database.py      DB connection
# crud.py          create/read/update/delete functions


from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import sessionLocal, engine
import models
from datetime import date,timedelta
from apscheduler.schedulers.background import BackgroundScheduler as BGS
from routers import expenses, subscriptions





models.Base.metadata.create_all(bind=engine)
app = FastAPI()


app.include_router(expenses.router)
app.include_router(subscriptions.router)


@app.get('/')
def read_root():
    return {"Message": "Expence Tracker API is running"}

def scheduled_process():
    db = sessionLocal()
    try:
        today = str(date.today())
        subs = db.query(models.Subscription).all()
        for s in subs:
            if s.charge_day == today:
                expense = models.Expense(
                    description=s.name,
                    amount=s.amount,
                    category="Subscription",
                    date_str=today
                )
                db.add(expense)
                s.charge_day = str(date.fromisoformat(today) + timedelta(days=int(s.billing_cycle)))
        db.commit()
    finally:
        db.close()
scheduler = BGS()
scheduler.add_job(scheduled_process,'cron',hour = 0, minute= 0)
scheduler.start()



# def get_db():
#     db = sessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
# @app.post("/expenses")
# # def add_expense(description:str,amount:float,category:str,date:str = str(date.today()), db:Session = Depends(get_db)):
# #     expense = models.Expense(description=description, amount = amount,category=category,date=date)
# #     db.add(expense)
# #     db.commit()
# #     db.refresh(expense)
# #     return expense
# @app.get("/expenses")
# # def get_expenses(db: Session = Depends(get_db)):
# #     return db.query(models.Expense).all()
# @app.delete("/expenses/{id}")
# # def remove_expense(id:int, db: Session=Depends(get_db)):
# #     expense = db.query(models.Expense).filter(models.Expense.id == id).first()
# #     db.delete(expense)
# #     db.commit()
# #     return {"message": "Expense deleted"}
# @app.delete("/expenses")
# # def restart_expenses(db: Session=Depends(get_db)):
# #     db.query(models.Expense).delete()
# #     db.commit()
# #     return {"Message":"Deleted database"}
# @app.put("/expenses/{id}") 
# # def update_expense(id:int,description:str,amount:float,category:str,date:str = str(date.today()),db:Session=Depends(get_db)):
# #     expense = db.query(models.Expense).filter(models.Expense.id == id).first()
# #     if not expense:
# #         return {"message": "expense not found"}
# #     expense.description = description
# #     expense.amount=amount
# #     expense.category=category
# #     expense.date=date
# #     db.commit()
# #     db.refresh(expense)
# #     return expense
# @app.get("/expenses/summary")
# # def total(db:Session=Depends(get_db)):
# #     expense = db.query(models.Expense).all()
# #     total = sum(e.amount for e in expense)
# #     return {"Total_all_time": total}
# @app.get("/expenses/today")
# # def total_today(db:Session=Depends(get_db)):
# #     expense = db.query(models.Expense).filter(models.Expense.date == str(date.today()))                
# #     total = sum(e.amount for e in expense)
# #     return {"Total_today": total}
# @app.get("/expenses/month")
# # def total_current_month(db:Session=Depends(get_db)):
# #     current_month = date.today().month
# #     current_year = date.today().year
# #     expenses = db.query(models.Expense).filter(
# #         extract('month',models.Expense.date) == current_month,
# #         extract('year',models.Expense.date) == current_year
# #     ).all()
# #     total = sum(e.amount for e in expenses)
# #     return {"Total_this_month": total}
# @app.get("/expenses/year")
# # def total_year(db:Session=Depends(get_db)):
# #     current_year = date.today().year
# #     expenses = db.query(models.Expense).filter(
# #         extract('year',models.Expense.date) == current_year).all()
# #     total = sum(e.amount for e in expenses)
# #     return {"Total_this_year": total}
# @app.get("/expenses/{category}/category")
# # def total_category(category:str,db:Session=Depends(get_db)):
# #     expense = db.query(models.Expense).filter(models.Expense.category == category).all()
# #     total = sum(e.amount for e in expense)
# #     return {"Total_by_category": total}
# @app.get("/expenses/reacuring")
# # def reacuring(db:Session=Depends(get_db)):
#     # month_past = date.today() - timedelta(days=30)
#     # expense = db.query(
#     #     func.lower(models.Expense.description),
#     #     func.count(func.distinct(models.Expense.date)),
#     #     func.sum(models.Expense.amount))\
#     #     .filter(models.Expense.date >= month_past)\
#     #     .filter(models.Expense.date <= str(date.today()))\
#     #     .group_by(func.lower(models.Expense.description))\
#     #     .having(func.count(func.distinct(models.Expense.date))>=3)\
#     #     .all() 
#     # return [{"description": e[0], "days": e[1], "spent_in_30_days": e[2] , "projected_yearly": round((e[2] / 30) * 365, 2)} for e in expense]










# @app.post("/subscription")
# def add_subscription(name:str,amount:float,billing_cycle:int,charge_day:str = str(date.today()),db:Session = Depends(get_db)):
# #     next_charge_date = str(date.fromisoformat(charge_day) + timedelta(days=billing_cycle))
# #     subscription = models.Subscription(
# #         name = name,
# #         amount=amount,
# #         billing_cycle=billing_cycle,
# #         charge_day=charge_day)
# #     db.add(subscription)
# #     db.commit()
# #     db.refresh(subscription)
# #     return {"subscription": subscription, "next_charge_date": next_charge_date}
# @app.get("/subscription")
# def get_subscription(db:Session = Depends(get_db)):
# #     return db.query(models.Subscription).all()
# @app.delete("/subscription/{id}")
# def remove_subscription(id:int, db: Session=Depends(get_db)):
# #     subscription = db.query(models.Subscription).filter(models.Subscription.id == id).first()
# #     db.delete(subscription)
# #     db.commit()
# #     return {"message": "Subscription deleted"}
# @app.delete("/subscription")
# def restart_subscription(db: Session=Depends(get_db)):
# #     db.query(models.Subscription).delete()
# #     db.commit()
# #     return {"Message":"Deleted database"}
# @app.put("/subscription/{id}") 
# def update_subscription(id:int,name:str,amount:float,billing_cycle:int,charge_day:str = str(date.today()),db:Session = Depends(get_db)):
# #     next_charge_date = str(date.fromisoformat(charge_day) + timedelta(days=billing_cycle))
# #     subscription = db.query(models.Subscription).filter(models.Subscription.id == id).first()
# #     if not subscription:
# #         return {"message": "subscription not found"}
# #     subscription.name = name
# #     subscription.amount=amount
# #     subscription.billing_cycle=billing_cycle
# #     subscription.charge_day=charge_day
# #     db.commit()
# #     db.refresh(subscription)
# #     return {"subscription": subscription, "next_charge_date": next_charge_date}
# @app.get("/subscription/year")
# def total_year_subscription(db:Session=Depends(get_db)):
# #     subscription = db.query(models.Subscription).all() 
# #     total = 0
# #     for s in subscription:
# #         if s.billing_cycle == "30":
# #             total += s.amount * 12
# #         elif s.billing_cycle == "365":
# #             total += s.amount
# #     return {"total_yearly_subscriptions": round(total, 2)}
# @app.get("/subscription/process")
# def process_subscription(db:Session=Depends(get_db)):
    # today = str(date.today())
    # subscriptions = db.query(models.Subscription).all()
    # charged = []
    # for s in subscriptions:
    #     if s.charge_day == today:
    #         expense = models.Expense(
    #             description = s.name,
    #             amount = s.amount,
    #             category = "Subscription",
    #             date = today
    #         )
    #         db.add(expense)
    #         s.charge_day = str(date.fromisoformat(today) + timedelta(days=int(s.billing_cycle)))
    #         charged.append(s.name)
    # db.commit()
    # return {"charged_today": charged}
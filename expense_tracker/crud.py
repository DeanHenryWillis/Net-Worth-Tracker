from sqlalchemy.orm import Session
from sqlalchemy import extract,func
import models
from datetime import date,timedelta



def add_expense(db:Session,description:str,amount:float,category:str,date_str:str):
    expense = models.Expense(description=description, amount = amount,category=category,date_str=date_str)
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense
def get_expenses(db: Session):
    return db.query(models.Expense).all()
def remove_expense(id:int, db: Session):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()
    db.delete(expense)
    db.commit()
    return {"message": "Expense deleted"}
def restart_expenses(db: Session):
    db.query(models.Expense).delete()
    db.commit()
    return {"Message":"Deleted database"}
def update_expense(db:Session,id:int,description:str,amount:float,category:str,date_str:str):
    expense = db.query(models.Expense).filter(models.Expense.id == id).first()
    if not expense:
        return {"message": "expense not found"}
    expense.description = description
    expense.amount=amount
    expense.category=category
    expense.date_str=date_str
    db.commit()
    db.refresh(expense)
    return expense
def total(db:Session):
    expense = db.query(models.Expense).all()
    total = sum(e.amount for e in expense)
    return {"Total_all_time": total}
def total_today(db:Session):
    expense = db.query(models.Expense).filter(models.Expense.date_str == str(date.today()))                
    total = sum(e.amount for e in expense)
    return {"Total_today": total}
def total_current_month(db:Session):
    current_month = date.today().month
    current_year = date.today().year
    expenses = db.query(models.Expense).filter(
        extract('month',models.Expense.date_str) == current_month,
        extract('year',models.Expense.date_str) == current_year
    ).all()
    total = sum(e.amount for e in expenses)
    return {"Total_this_month": total}
def total_year(db:Session):
    current_year = date.today().year
    expenses = db.query(models.Expense).filter(
        extract('year',models.Expense.date_str) == current_year).all()
    total = sum(e.amount for e in expenses)
    return {"Total_this_year": total}
def total_category(category:str,db:Session):
    expense = db.query(models.Expense).filter(models.Expense.category == category).all()
    total = sum(e.amount for e in expense)
    return {"Total_by_category": total}
def reacuring(db:Session):
    month_past = date.today() - timedelta(days=30)
    expense = db.query(
        func.lower(models.Expense.description),
        func.count(func.distinct(models.Expense.date_str)),
        func.sum(models.Expense.amount))\
        .filter(models.Expense.date_str >= month_past)\
        .filter(models.Expense.date_str <= str(date.today()))\
        .group_by(func.lower(models.Expense.description))\
        .having(func.count(func.distinct(models.Expense.date_str))>=3)\
        .all() 
    return [{"description": e[0], "days": e[1], "spent_in_30_days": e[2] , "projected_yearly": round((e[2] / 30) * 365, 2)} for e in expense]



def add_subscription(db:Session,name:str,amount:float,billing_cycle:int,charge_day:str):
    next_charge_date = str(date.fromisoformat(charge_day) + timedelta(days=billing_cycle))
    subscription = models.Subscription(
        name = name,
        amount=amount,
        billing_cycle=billing_cycle,
        charge_day=charge_day)
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return {"subscription": subscription, "next_charge_date": next_charge_date}
def get_subscription(db:Session):
    return db.query(models.Subscription).all()
def remove_subscription(id:int, db: Session):
    subscription = db.query(models.Subscription).filter(models.Subscription.id == id).first()
    db.delete(subscription)
    db.commit()
    return {"message": "Subscription deleted"}
def restart_subscription(db: Session):
    db.query(models.Subscription).delete()
    db.commit()
    return {"Message":"Deleted database"}
def update_subscription(db:Session,id:int,name:str,amount:float,billing_cycle:int,charge_day:str):
    next_charge_date = str(date.fromisoformat(charge_day) + timedelta(days=billing_cycle))
    subscription = db.query(models.Subscription).filter(models.Subscription.id == id).first()
    if not subscription:
        return {"message": "subscription not found"}
    subscription.name = name
    subscription.amount=amount
    subscription.billing_cycle=billing_cycle
    subscription.charge_day=charge_day
    db.refresh(subscription)
    db.commit()
    return {"subscription": subscription, "next_charge_date": next_charge_date}
def total_year_subscription(db:Session):
    subscription = db.query(models.Subscription).all() 
    total = 0
    for s in subscription:
        if s.billing_cycle == 30:
            total += s.amount * 12
        elif s.billing_cycle == 365:
            total += s.amount
    return {"total_yearly_subscriptions": round(total, 2)}
def process_subscription(db:Session):
    today = str(date.today())
    subscriptions = db.query(models.Subscription).all()
    charged = []
    for s in subscriptions:
        if s.charge_day == today:
            expense = models.Expense(
                description = s.name,
                amount = s.amount,
                category = "Subscription",
                date_str = today
            )
            db.add(expense)
            s.charge_day = str(date.fromisoformat(today) + timedelta(days=int(s.billing_cycle)))
            charged.append(s.name)
    db.commit()
    return {"charged_today": charged}
from sqlalchemy import Column, Integer, String, Float
from database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True,index=True)
    description = Column(String)
    amount= Column(Float)
    category = Column(String)
    date_str = Column(String)

class Subscription(Base):
    __tablename__ = "subscription"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    amount = Column(Float)
    billing_cycle = Column(Integer)
    charge_day = Column(String)
    next_charge_date = Column(String)
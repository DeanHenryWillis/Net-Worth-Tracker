# Net-Worth-Tracker
FastAPI backbone for Apple App

## Features
- CRUD for expenses and Subscriptions
- Subscription management and auto calculations
- Spending summaries by all time, day, month, year
- Category breakdowns
- Recurring expense detection with yearly projections

## Used
- Python
- FastAPI
- SQLAlchemy
- SQLite
- APScheduler

## Installation
1. Clone the repo
2. Install dependencies: `pip install fastapi uvicorn sqlalchemy apscheduler`
3. Run the server: `python3 -m uvicorn main:app --reload`
4. Visit `http://localhost:8000/docs`

### Expenses
- `GET /expenses` — get all expenses
- `POST /expenses` — add an expense
- `PUT /expenses/{id}` — update an expense
- `DELETE /expenses/{id}` — delete an expense
- Etc

### Subscriptions
- `GET /subscription` — get all subscriptions
- `POST /subscription` — add a subscription
- `PUT /subscription/{id}` — update a subscription
- `DELETE /subscription/{id}` — delete a subscription
- Etc

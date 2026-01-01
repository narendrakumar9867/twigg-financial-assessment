import random
from decimal import Decimal
from datetime import date, timedelta

from app.db.database import SessionLocal, engine, Base
from app.models import User, BankTransaction, MutualFundHolding, EquityHolding

def create_seed_data():
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    try:
        if db.query(User).count() > 0:
            print("seed data already exists. skipping...")
            return
        
        users_data = [
            {"name": "kumar"},
            {"name": "rakesh"},
            {"name": "sahil"}
        ]
        
        users = []
        for user_data in users_data:
            user = User(**user_data)
            db.add(user)
            users.append(user)
            
        db.commit()
        print(f"created {len(users)} users")
        
        categories = ['food', 'travel', 'shopping', 'bills', 'other']
        merchants = {
            'food': ['zomato', 'swiggy', 'starbucks'],
            'travel': ['uber', 'ola', 'rapido'],
            'shopping': ['amazon', 'flipkart', 'Dmart'],
            'bills': ['airtel', 'jio', 'VI'],
            'other': ['ATM withdrawal', 'bank charges', 'misc']
        }
        
        total_transactions = 0
        for user in users:
            num_transactions = random.randint(25,35)
            
            for _ in range(num_transactions):
                category = random.choice(categories)
                merchant = random.choice(merchants[category])
                
                amount_ranges = {
                    'food': (-50, -2000),
                    'travel': (-50, -1500),
                    'shopping': (-500, -5000),
                    'bills': (-500, -5000),
                    'other': (-100, -2000)
                }
                
                min_amt, max_amt = amount_ranges[category]
                amount = Decimal(random.randint(min_amt, max_amt))
                
                trans_date = date.today() - timedelta(days=random.randint(1, 90))
                
                transaction = BankTransaction(
                    user_id=user.id,
                    amount=amount,
                    category=category,
                    merchant=merchant,
                    transaction_date=trans_date
                )
                db.add(transaction)
                total_transactions += 1
                
        db.commit()
        print(f"created {total_transactions} bank transactions")
        
        mutual_funds = [
            "HDFC Balanced Advantage Fund",
            "SBI Bluechip Fund",
            "ICICI Prudential Equity & Debt Fund",
            "Axis Midcap Fund",
            "Mirae Asset Large Cap Fund"
        ]
        
        total_mf = 0
        for user in users:
            num_funds = random.randint(5,8)
            selected_funds = random.sample(mutual_funds, num_funds)
            
            for fund_name in selected_funds:
                invested = Decimal(random.randint(10000, 100000))
                change_percent = random.uniform(-15,35)
                current = invested * Decimal(1 + change_percent / 100)
                
                holding = MutualFundHolding(
                    user_id=user.id,
                    scheme_name=fund_name,
                    invested_value=invested,
                    current_value=current
                )
                db.add(holding)
                total_mf += 1
                
        db.commit()
        print(f"created {total_mf} mutual fund holdings")
        
        stocks = [
            "Reliance Industries", "TCS", "Infosys", "HDFC Bank",
            "ICICI Bank", "Bharti Airtel", "ITC", "State Bank of India",
            "Maruti Suzuki", "Bajaj Finance", "Titan Company"
        ]
        
        total_equity = 0
        for user in users:
            num_stocks = random.randint(6, 10)
            selected_stocks = random.sample(stocks, num_stocks)
            
            for stock_name in selected_stocks:
                quantity = random.randint(5,100)
                change_percent = random.uniform(-25,50)
                
                holding = EquityHolding(
                    user_id=user.id,
                    stock_name=stock_name,
                    quantity=quantity,
                )
                db.add(holding)
                total_equity += 1
        
        db.commit()
        print(f"created {total_equity} equity holdings")
        
    except Exception as e:
        print(f"error creating seed data: {e}")
        db.rollback()
    finally:
        db.close()
        
if __name__ == "__main__":
    create_seed_data()
    
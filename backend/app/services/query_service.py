from sqlalchemy.orm import Session
from sqlalchemy import func, and_, or_
from typing import Dict, Any, List
from datetime import datetime, timedelta, date
from decimal import Decimal

from app.models import User, BankTransaction, MutualFundHolding, EquityHolding


class QueryService:
    def __init__(self, db: Session):
        self.db = db
    
    def execute_query(self, user_id: str, query_plan: Dict[str, Any]) -> Dict[str, Any]:
        intent = query_plan.get("intent", "read")
        operation = query_plan.get("operation", "select")
        
        if intent == "write" and operation == "insert":
            table = query_plan.get("table")
            data = query_plan.get("data", {})
            
            if table == "bank_transactions":
                return self.insert_transaction(user_id, data)
            elif table == "mutual_fund_holdings":
                return self.insert_mutual_fund(user_id, data)
            elif table == "equity_holdings":
                return self.insert_equity(user_id, data)
            else:
                return {"success": False, "error": "Unknown table"}
        
        result = {
            "user_id": user_id,
            "intent": query_plan.get("intent", ""),
            "data": {}
        }
        
        tables = query_plan.get("tables", [])
        filters = query_plan.get("filters", {})
        aggregations = query_plan.get("aggregations", [])
        
        if "bank_transactions" in tables:
            result["data"]["bank_transactions"] = self._query_bank_transactions(
                user_id, filters, aggregations
            )
        
        if "mutual_fund_holdings" in tables:
            result["data"]["mutual_fund_holdings"] = self._query_mutual_funds(
                user_id, filters, aggregations
            )
        
        if "equity_holdings" in tables:
            result["data"]["equity_holdings"] = self._query_equities(
                user_id, filters, aggregations
            )
        
        return result
    
    def _query_bank_transactions(self, user_id: str, filters: Dict, aggregations: List) -> Dict[str, Any]:
        query = self.db.query(BankTransaction).filter(
            BankTransaction.user_id == user_id
        )
        
        if "category" in filters:
            query = query.filter(BankTransaction.category == filters["category"])
        
        if "date_range" in filters:
            date_range = filters["date_range"]
            if "start" in date_range:
                start_date = datetime.strptime(date_range["start"], "%Y-%m-%d").date()
                query = query.filter(BankTransaction.transaction_date >= start_date)
            if "end" in date_range:
                end_date = datetime.strptime(date_range["end"], "%Y-%m-%d").date()
                query = query.filter(BankTransaction.transaction_date <= end_date)
        
        transactions = query.all()
        
        result = {
            "count": len(transactions),
            "transactions": []
        }
        
        if aggregations:
            amounts = [float(t.amount) for t in transactions]
            
            if "sum" in aggregations:
                result["total_amount"] = sum(amounts)
            
            if "average" in aggregations:
                result["average_amount"] = sum(amounts) / len(amounts) if amounts else 0
            
            if "count" in aggregations:
                result["transaction_count"] = len(transactions)
            
            category_totals = {}
            for t in transactions:
                cat = t.category
                if cat not in category_totals:
                    category_totals[cat] = 0
                category_totals[cat] += float(t.amount)
            result["category_breakdown"] = category_totals
        
        for t in transactions[:20]:
            result["transactions"].append({
                "date": t.transaction_date.isoformat(),
                "amount": float(t.amount),
                "category": t.category,
                "merchant": t.merchant
            })
        
        return result
    
    def _query_mutual_funds(self, user_id: str, filters: Dict, aggregations: List) -> Dict[str, Any]:
        query = self.db.query(MutualFundHolding).filter(
            MutualFundHolding.user_id == user_id
        )
        
        holdings = query.all()
        
        result = {
            "count": len(holdings),
            "holdings": []
        }
        
        total_invested = 0
        total_current = 0
        
        for h in holdings:
            invested = float(h.invested_value)
            current = float(h.current_value)
            
            total_invested += invested
            total_current += current
            
            result["holdings"].append({
                "scheme_name": h.scheme_name,
                "invested_value": invested,
                "current_value": current
            })
        
        result["total_invested"] = total_invested
        result["total_current_value"] = total_current
        result["total_profit_loss"] = total_current - total_invested
        result["overall_return_percentage"] = round(
            ((total_current - total_invested) / total_invested * 100) if total_invested > 0 else 0,
            2
        )
        
        return result
    
    def _query_equities(
        self, user_id: str, filters: Dict, aggregations: List) -> Dict[str, Any]:
        query = self.db.query(EquityHolding).filter(
            EquityHolding.user_id == user_id
        )
        
        holdings = query.all()
        
        result = {
            "count": len(holdings),
            "holdings": []
        }
        
        total_invested = 0
        total_current = 0
        
        for h in holdings:
            current = float(h.current_price) * h.quantity
            total_current += current
            
            result["holdings"].append({
                "stock_name": h.stock_name,
                "quantity": h.quantity,
                "current_price": float(h.current_price),
                "current_value": current
            })
        
        result["total_invested"] = total_invested
        result["total_current_value"] = total_current
        result["total_profit_loss"] = total_current - total_invested
        result["overall_return_percentage"] = round(
            ((total_current - total_invested) / total_invested * 100) if total_invested > 0 else 0,
            2
        )
        
        return result
    
    def insert_transaction(self, user_id: str, data: Dict) -> Dict:
        try:
            transaction = BankTransaction(
                user_id=user_id,
                amount=Decimal(str(data['amount'])),
                category=data['category'],
                merchant=data['merchant'],
                transaction_date=date.fromisoformat(data.get('transaction_date', date.today().isoformat()))
            )
            self.db.add(transaction)
            self.db.commit()
            
            return {
                "success": True,
                "message": f"Added transaction: {data['merchant']} for ₹{abs(float(data['amount']))}"
            }
        except Exception as e:
            self.db.rollback()
            return {"success": False, "error": str(e)}

    def insert_mutual_fund(self, user_id: str, data: Dict) -> Dict:
        try:
            fund = MutualFundHolding(
                user_id=user_id,
                scheme_name=data['scheme_name'],
                invested_value=Decimal(str(data['invested_value'])),
                current_value=Decimal(str(data.get('current_value', data['invested_value'])))
            )
            self.db.add(fund)
            self.db.commit()
            
            return {
                "success": True,
                "message": f"Added mutual fund: {data['scheme_name']} with investment ₹{data['invested_value']}"
            }
        except Exception as e:
            self.db.rollback()
            return {"success": False, "error": str(e)}

    def insert_equity(self, user_id: str, data: Dict) -> Dict:
        try:
            equity = EquityHolding(
                user_id=user_id,
                stock_name=data['stock_name'],
                quantity=int(data['quantity']),
                current_price=Decimal(str(data.get('current_price', data['purchase_price'])))
            )
            self.db.add(equity)
            self.db.commit()
            
            return {
                "success": True,
                "message": f"Added {data['quantity']} shares of {data['stock_name']} at ₹{data['purchase_price']}"
            }
        except Exception as e:
            self.db.rollback()
            return {"success": False, "error": str(e)}

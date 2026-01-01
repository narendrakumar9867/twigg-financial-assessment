import json
from typing import Dict, Any, Optional
from app.core.config import settings

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class LLMService:
    def __init__(self):
        self.provider = self._detect_provider()
        self._initialize_client()
    
    def _detect_provider(self) -> str:
        if settings.OPENAI_API_KEY and OPENAI_AVAILABLE:
            return "openai"
        else:
            raise ValueError("No LLM API key configured. Set OPENAI_API_KEY")
    
    def _initialize_client(self):
        if self.provider == "openai":
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = "gpt-4o-mini"
    
    def analyze_query(self, query: str, user_id: str) -> Dict[str, Any]:    
        system_prompt = """You are a financial data assistant. Analyze the user's question and determine:
        1. What is the INTENT: "read" (fetch data) or "write" (insert data)
        2. Which database tables are needed
        3. What filters or conditions to apply
        4. What aggregations or calculations are needed

        Database Schema:
        - users: id, name, email
        - bank_transactions: user_id, amount, category (food/travel/shopping/bills/salary/entertainment/other), merchant, transaction_date
        - mutual_fund_holdings: user_id, scheme_name, invested_value, current_value, purchase_date
        - equity_holdings: user_id, stock_name, quantity, purchase_price, current_price, purchase_date

        Examples of READ queries:
        - "What's my total spending on food?"
        - "Show me all my mutual funds"
        - "Which stocks are performing worst?"

        Examples of WRITE queries:
        - "I spent 2500 on shopping at Amazon" → INSERT bank_transaction
        - "I bought 15 shares of Infosys at 1620" → INSERT equity_holding
        - "I invested 50000 in HDFC Index Fund" → INSERT mutual_fund_holding

        Respond ONLY with a JSON object (no markdown, no explanation) with this structure:
        {
        "intent": "read" or "write",
        "operation": "select" or "insert",
        "table": "table_name",
        "data": {
            // For INSERT: the data to insert
            "amount": -2500,
            "category": "shopping",
            "merchant": "Amazon",
            "transaction_date": "2025-01-12"
        },
        "filters": {},
        "aggregations": [],
        "description": "brief description"
        }"""

        user_prompt = f"""
        User ID: {user_id}
        Question: {query}
        Analyze this question and provide the query plan."""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.1
                )
                content = response.choices[0].message.content
            
            content = content.strip()
            if content.startswith("```json"):
                content = content[7:]
            if content.startswith("```"):
                content = content[3:]
            if content.endswith("```"):
                content = content[:-3]
            content = content.strip()
            
            query_plan = json.loads(content)
            return query_plan
            
        except Exception as e:
            print(f"LLM analysis error: {e}")
            return {
                "tables": ["bank_transactions"],
                "filters": {},
                "aggregations": [],
                "sorting": {},
                "intent": "Unable to analyze query"
            }
    
    def generate_response(self, query: str, data: Dict[str, Any]) -> str:
        system_prompt = """You are a helpful financial assistant. Generate a clear, concise response based on the data provided.
        - Use natural language
        - Include relevant numbers and insights
        - Be conversational but professional
        - If data shows trends, mention them
        - Keep response under 200 words"""

        user_prompt = f"""User asked: "{query}"

        Retrieved data:
        {json.dumps(data, indent=2, default=str)}
        Generate a natural language response answering their question."""

        try:
            if self.provider == "openai":
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=0.7
                )
                return response.choices[0].message.content
            
        except Exception as e:
            print(f"LLM response generation error: {e}")
            return "I apologize, but I'm having trouble generating a response right now."

llm_service = LLMService()
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS bank_transactions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    amount NUMERIC(12, 2) NOT NULL,
    category TEXT NOT NULL CHECK ( category IN ('food', 'travel', 'shopping' , 'bills' , 'other')),
    merchant TEXT NOT NULL,
    transaction_date DATE NOT NULL,
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS mutual_fund_holdings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    scheme_name TEXT NOT NULL,
    invested_value NUMERIC(12, 2) NOT NULL CHECK (invested_value > 0),
    current_value NUMERIC(12, 2) NOT NULL CHECK (current_value > 0),
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS equity_holdings (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    stock_name TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    current_price NUMERIC(12, 2) NOT NULL CHECK (current_price > 0),
    create_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_bank_transactions_user_id ON bank_transactions(user_id);
CREATE INDEX IF NOT EXISTS idx_bank_transactions_date ON bank_transactions(transaction_date);
CREATE INDEX IF NOT EXISTS idx_bank_transactions_category ON bank_transactions(category);

CREATE INDEX IF NOT EXISTS idx_mutual_fund_holdings_user_id ON mutual_fund_holdings(user_id);
CREATE INDEX IF NOT EXISTS idx_equity_holdings_user_id ON equity_holdings(user_id);


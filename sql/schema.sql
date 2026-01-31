-- Schema for Yandex Plus Subscriptions
CREATE TABLE subscriptions (
    user_id INTEGER,
    service VARCHAR(50),
    city VARCHAR(50),
    subscription_date DATE,
    price DECIMAL(10, 2),
    is_active BOOLEAN
);
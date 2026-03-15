from typing import Dict, Optional
import uuid

# База данных пользователей (в памяти)
users_db = {
    "user123": {
        "id": str(uuid.uuid4()),
        "username": "user123",
        "password": "password123",  # В реальном проекте хранить хеш!
        "name": "Иван Петров",
        "email": "ivan@example.com"
    },
    "alice": {
        "id": str(uuid.uuid4()),
        "username": "alice",
        "password": "alice123",
        "name": "Алиса Смирнова",
        "email": "alice@example.com"
    }
}

# Товары для задания 3.2
products_db = [
    {"product_id": 123, "name": "Smartphone", "category": "Electronics", "price": 599.99},
    {"product_id": 456, "name": "Phone Case", "category": "Accessories", "price": 19.99},
    {"product_id": 789, "name": "Iphone", "category": "Electronics", "price": 1299.99},
    {"product_id": 101, "name": "Headphones", "category": "Accessories", "price": 99.99},
    {"product_id": 202, "name": "Smartwatch", "category": "Electronics", "price": 299.99}
]

def get_user_by_username(username: str) -> Optional[Dict]:
    """Получить пользователя по имени"""
    return users_db.get(username)

def validate_user_credentials(username: str, password: str) -> Optional[Dict]:
    """Проверить учетные данные пользователя"""
    user = get_user_by_username(username)
    if user and user["password"] == password:
        return user
    return None
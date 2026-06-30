# database/models.py

from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import declarative_base, relationship

# Базовый класс для всех моделей. SQLAlchemy будет использовать его для создания таблиц.
Base = declarative_base()

class User(Base):
    """
    Модель пользователя Telegram.
    """
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    telegram_id = Column(Integer, unique=True, nullable=False) # ID пользователя в Telegram
    username = Column(String(255))
    
    # Связь с продуктами. Один пользователь может иметь много продуктов.
    products = relationship("Product", back_populates="owner")

class Product(Base):
    """
    Модель продукта в виртуальном холодильнике пользователя.
    """
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False) # Название продукта (например, "Молоко")
    quantity = Column(String(50))             # Количество (например, "1 литр")
    expiry_date = Column(String(50))          # Срок годности (например, "2026-07-15")
    
    # Внешний ключ, связывающий продукт с пользователем.
    user_id = Column(Integer, ForeignKey('users.telegram_id'), nullable=False)
    
    # Связь с моделью User.
    owner = relationship("User", back_populates="products")
# Файл: handlers/start.py

from aiogram import Router
from aiogram.filters import CommandStart # Импорт фильтра для команды /start
from aiogram.types import Message      # Обязательно: класс Message

# Создаем экземпляр Роутера
router = Router(name="start_router") 

# Привязываем декоратор .message() с фильтром CommandStart()
@router.message(CommandStart())        
async def handle_start(message: Message):
    user_name = message.from_user.full_name
    text = f"Привет, {user_name}! 👋 Я CookMate."
    
    # ЭТОТ ВЫЗОВ ОБЯЗАТЕЛЕН!
    await message.answer(text)         
# handlers/menu.py

from aiogram import Router

# Создаем роутер для будущего меню
router = Router(name="menu_router")

# TODO: Здесь будут хендлеры для команд /help, /my_products и т.д.
# Пример того, как это будет выглядеть:
# @router.message(Command("help"))
# async def handle_help(message: Message):
#     await message.answer("Справка по использованию бота.")
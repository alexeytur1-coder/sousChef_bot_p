import logging
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties
from aiogram.enums import ParseMode

# Импортируем роутеры из папки handlers
from handlers.start import router as start_router

async def main():
    # Настройка логирования
    logging.basicConfig(level=logging.INFO)
    
    try:
        import config # Убедитесь, что у вас есть файл config.py с API_TOKEN
        logger = logging.getLogger(__name__)
        
        # --- ИНИЦИАЛИЗАЦИЯ ---
        bot_properties = DefaultBotProperties(parse_mode=ParseMode.HTML)
        bot = Bot(token=config.API_TOKEN, default=bot_properties)
        dp = Dispatcher()
        # --------------------

    except Exception as e:
        # Этот блок теперь ловит ТОЛЬКО ошибки СТАРТА (например, нет файла config или неверный токен)
        logging.error(f"Произошла критическая ошибка при инициализации: {e}")
        return # Если старт не удался, выходим из функции

    # Если мы дошли сюда, значит бот создан успешно.
    logger.info("Бот запускается...")

    # --- ЭТОТ КОД ДОЛЖЕН БЫТЬ СНАРУЖИ БЛОКА TRY ---
    # Регистрация обработчиков
    dp.include_router(start_router)
    
    # Запуск бота
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
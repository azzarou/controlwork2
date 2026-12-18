import asyncio
import logging
from aiogram.types import BotCommand
from config import bot, main_dp
from handlers import commands, fsm_add_book
from database import main_db


async def set_commands():
    commands = [
        BotCommand(command='start', description='Старт бота'),
        BotCommand(command='add_book', description='Добавить книгу'),
        BotCommand(command='books', description='Посмотреть каталог')
    ]
    await bot.set_my_commands(commands)


async def on_startup():
    await main_db.init_db()
    await set_commands()


main_dp.include_router(router=commands.router_commands)
main_dp.include_router(router=fsm_add_book.router_fsm)
main_dp.startup.register(on_startup)


if __name__ == '__main__':
    if not bot:
        raise SystemExit('Укажите TOKEN_BOT в файле .env')
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main_dp.start_polling(bot, handle_as_tasks=False))
import random

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart, CommandObject
from aiogram.types import Message
from environs import Env

from bot.handlers.user_comands import router


def on_startup():
    print("Bot startup")

async def main():
    env = Env()
    env.read_env("./.env")

    bot = Bot(
        token=env("TOKEN"),
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )

    dp = Dispatcher()

    dp.include_routers(
        router
    )

    @dp.message(Command('random'))
    async def random_int(message: Message, command: CommandObject):
        await message.answer(f"Random int {random.randint(1, int(command.args))}")

    # @dp.message()
    # async def echo(message: Message):
    #     await message.answer(f"<b> {message.text} </b>")

    on_startup()
    await dp.start_polling(bot)


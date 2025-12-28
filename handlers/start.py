from aiogram import F, Router, types
from aiogram.filters import Command
from keyboards.main_menu import get_main_menu

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Здравствуйте, это бот для онлайн записи на услуги",
        reply_markup=get_main_menu()
    )

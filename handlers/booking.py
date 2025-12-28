from aiogram import F, Router, types, Bot
from aiogram.fsm.context import FSMContext
from states.booking import Booking
from services.validation import normalize_phone
from keyboards.booking import get_cancel
from keyboards.main_menu import get_main_menu
from config_reader import config
router = Router()

@router.message(F.text == 'Записаться')
async def cmd_booking(message: types.Message, state: FSMContext):
    await state.set_state(Booking.choosing_name)
    await message.answer(
        "Ваше имя:",
        reply_markup=get_cancel()
        )

@router.message(F.text =='❌Отмена')
async def cmd_cancel(message: types.Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Запись отменена!",
        reply_markup = get_main_menu()
    )

@router.message(Booking.choosing_name)
async def cmd_name(message: types.Message, state: FSMContext):
    
    await state.update_data(name=message.text)
    await state.set_state(Booking.choosing_phone)
    await message.answer("Ваш номер:")
    

@router.message(Booking.choosing_phone)
async def cmd_phone(message: types.Message, state: FSMContext):
    phone = normalize_phone(message.text)
    if phone is None:
        await message.answer(
            "Неверный номер. Введите телефон в формате +79991234567"
        )
        return
    await state.update_data(phone=phone)
    await state.set_state(Booking.choosing_comment)
    await message.answer("Комментарий:")
    
@router.message(Booking.choosing_comment)
async def cmd_comment(message: types.Message, state: FSMContext, bot: Bot):
    await state.update_data(comment = message.text.lower())
    data = await state.get_data()
    await state.clear()
    text_for_admin = (
    "Новая запись!\n"
    f"Имя: {data['name']}\n"
    f"Номер: {data['phone']}\n"
    f"Комментарий к записи: {data['comment']}\n"
    )
    await bot.send_message(config.admin_id, text_for_admin)
    text = (
    f"Вы успешно записаны на имя {data['name']}\n"
    f"Ваш номер: {data['phone']}\n"
    f"Комментарий к записи: {data['comment']}\n"
    "Спасибо, заявка отправленная администратору!"
    )
    await message.answer(text, reply_markup=get_main_menu())
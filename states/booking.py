from aiogram.fsm.state import StatesGroup, State


class Booking(StatesGroup):
    choosing_name = State()
    choosing_phone = State()
    choosing_comment = State()
from aiogram import types
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def get_main_menu() -> types.ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="Записаться")
    kb.button(text="Услуги")
    kb.button(text="Контакты")
    kb.adjust(3)
    return kb.as_markup(resize_keyboard=True)
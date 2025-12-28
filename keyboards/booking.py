from aiogram import types
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def get_cancel() -> types.ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="❌Отмена")
    return kb.as_markup(resize_keyboard=True)
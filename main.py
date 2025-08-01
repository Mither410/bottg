import telebot
from telebot import types
import os

BOT_TOKEN= os.getenv('8031245715:AAE6VNw6v6utZZjer1sGNa97Kx-pbOSI2Kk')

@BOT_TOKEN.message_handler(content_types=['photo'])
def get_photo(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton('Перейти на сайт', url='https://www.youtube.com/watch?v=dQw4w9WgXcQ'))
    BOT_TOKEN.send_message(message, "Какое красивое фото!", reply_markup=markup)

BOT_TOKEN.polling(none_stop=True)

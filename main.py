
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
import asyncio
import logging
from aiogram.filters import CommandStart
import wikipedia 
from inline import language_keybard, like_keyboard
from reply import main_menu
from states import Feedbackstate
from texts import TEXT
from googletrans import Translator
import asyncio



logging.basicConfig(level=logging.INFO)

TOKEN="8359480287:AAFCdEX3yE4JAVpRv8UKx9C6Pn0ODQBAC5k"
ADMIN_ID=6586504067

bot=Bot(TOKEN)
dp = Dispatcher()

user_lang={}
last_answer={}


async def tarjima():
    translator = Translator()
    try:
        natija = await translator.translate("salom", dest="ru")
        natija = await translator.translate("salom", dest="eng")
        natija = await translator.translate("привет", dest="uz")
        print(natija.text)
        print(natija.src)
    except:
        print("xatolik")


asyncio.run(tarjima())

# @dp.message(CommandStart())
# async def start_handler(message:Message):
#     name = message.from_user.full_name
#     await message.answer(
#         TEXT["uz"]["welcome"].format(full_name=name),
#         reply_markup=language_keybard
#     )
# @dp.callback_query(F.data.startswith("lang"))
# async def lang_hanler(call: CallbackQuery): 
#     lang = call.data.split("_")[1]
#     user_lang[call.from_user.id]=lang

#     await call.message.answer(
#         TEXT[lang]["search"],
#         reply_markup=main_menu
#     )
#     await call.answer()



# @dp.message()
# async def search_henler(message:Message):
#     uid = message.from_user.id
#     if uid not in user_lang:
#         return
    
#     lang=user_lang[uid]
#     query=message.text

#     answer=f"🔎 ({lang.upper()}) Natija:\n\n{query}" 
#     last_answer[uid]=answer

#     await message.answer(answer)
#     await message.answer(TEXT[lang]["like"], reply_markup=like_keyboard)


# @dp.callback_query(F.data=="like_yes")
# async def like_handler(call:CallbackQuery):
#     lang = user_lang.get(call.from_user.id,"uz")

#     await call.message.answer(TEXT["leng"]["thanks"])

#     await bot.send_message(
#         ADMIN_ID,
#         f"👍LIKE\n"
#         f"User: {call.from_user.full_name}\n"
#         f"ID: {call.from_user.id}\n\n"
#         f"{last_answer.get(call.from_user.id)}"
#     )
#     await call.answer()


# @dp.callback_query(F.data == "like_no")
# async def dislike_handler(call: CallbackQuery, state: FSMContext):
#     lang = user_lang.get(call.from_user.id, "uz")
#     await state.set_state(Feedbackstate.waiting_text)
#     await call.message.answer(TEXT[lang]["dislike"])
#     await call.answer()


# @dp.message(Feedbackstate.waiting_text)
# async def feedback_handler(message: Message, state: FSMContext):
#     lang = user_lang.get(message.from_user.id, "uz")

#     await bot.send_message(
#         ADMIN_ID,
#         f"👎LIKE\n"
#         f"User: {message.from_user.full_name}\n"
#         f"ID:  {message.from_user.id}\n\n"
#         f"message.text"
#     )

#     await message.answer(TEXT[lang]["sent"])
#     await state.clear()




async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

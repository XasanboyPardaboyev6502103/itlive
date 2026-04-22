from aiogram import Bot,Dispatcher,F
from aiogram.types import Message,CallbackQuery
from aiogram.filters import Command
from asyncio import run
from buttons import birinchi_menu,kurslarimiz

TOKEN="6344009182:AAFmXHuyFP0BTbmQs0RSwmshJPxRVxwB1qU"

bot=Bot(token=TOKEN)

dp=Dispatcher()


@dp.callback_query(F.data=="found")
async def foundation(callback:CallbackQuery):
    await callback.bot.edit_message_text(text="""
IT Cosmetics offers a range of high-coverage, skin-loving foundations and CC creams developed with plastic surgeons and dermatologists, often featuring SPF 50+ and hydrating ingredients like hyaluronic acid 
IT Cosmetics
IT Cosmetics
 +1
. Popular options include IT Cosmetics Bye Bye Foundation, Your Skin But Better Foundation + Skincare, and the Do It All Sheer Tint Face Balm
""",message_id=callback.message.message_id,chat_id=callback.message.chat.id)

@dp.message(F.text=="IT haqida")
async def it_haqida(message:Message):
    await message.answer("""
IT (Axborot texnologiyalari) — bu kompyuter tizimlari, dasturiy ta'minot, ma'lumotlarni yaratish, saqlash, qayta ishlash va himoya qilish bilan bog'liq texnologiyalar majmuidir. U dasturlash, tarmoqlar, ma'lumotlar bazasi va sun'iy intellekt kabi yo'nalishlarni qamrab olib, zamonaviy dunyoda hayotning barcha sohalarini boshqaradi
""")



@dp.message(F.text=="IT kurslarimiz")
async def it_kurslarimiz(message:Message):
    await message.answer("IT kurslarimiz quyidagilardan iborat",reply_markup=kurslarimiz)

@dp.message(Command("start"))
async def start(message:Message):
    await message.answer(f"salom {message.from_user.full_name}",reply_markup=birinchi_menu)



async def main():
    await dp.start_polling(bot)

run(main())
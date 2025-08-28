from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
import json

TOKEN = "8278148334:AAG8n-jRDAozzdA8ueWxGSDC1GcexKzmrw4"
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# حافظه‌ی امتیازات (user_id: score)
scores = {}

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton(
        "🎮 شروع بازی مار",
        web_app=types.WebAppInfo(url="https://alimeisami456-del.github.io/marbazy/")  # آدرس اپت
    ))
    keyboard.add(types.InlineKeyboardButton(
        "🏆 جدول امتیازات", callback_data="leaderboard"
    ))
    await message.answer("سلام! یکی از گزینه‌ها رو انتخاب کن:", reply_markup=keyboard)

# وقتی کاربر از بازی امتیاز فرستاد
@dp.message_handler(content_types="web_app_data")
async def web_app(message: types.Message):
    try:
        data = json.loads(message.web_app_data.data)
        score = int(data["score"])
    except:
        score = 0

    user = message.from_user
    user_name = user.first_name or "کاربر"

    # ذخیره‌ی بالاترین امتیاز کاربر
    if user.id not in scores or score > scores[user.id]["score"]:
        scores[user.id] = {"name": user_name, "score": score}

    await message.answer(f"🎉 {user_name}، امتیازت ثبت شد: {score}")

# دکمه‌ی جدول امتیازات
@dp.callback_query_handler(lambda c: c.data == "leaderboard")
async def leaderboard(callback: types.CallbackQuery):
    if not scores:
        await callback.message.answer("هنوز هیچ امتیازی ثبت نشده 😅")
        return

    # مرتب‌سازی امتیازات
    top = sorted(scores.values(), key=lambda x: x["score"], reverse=True)[:10]

    text = "🏆 جدول بهترین‌ها:\n\n"
    for i, user in enumerate(top, start=1):
        text += f"{i}. {user['name']} — {user['score']} امتیاز\n"

    await callback.message.answer(text)

executor.start_polling(dp)

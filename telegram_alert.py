# telegram_alert.py

import asyncio
from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID

# 🔁 سوئیچ بین Mock و Real Mode
USE_TELEGRAM = False   # True → ارسال واقعی تلگرام، False → فقط چاپ پیام

# نسخه واقعی Bot (برای async در نسخه 20+)
try:
    from telegram import Bot
    bot = Bot(token=TELEGRAM_TOKEN)
except ImportError:
    bot = None


def send_alert(message: str):
    """
    ارسال هشدار تلگرام.
    اگر USE_TELEGRAM = False باشد → فقط چاپ می‌شود (Mock Mode).
    """
    if not USE_TELEGRAM or bot is None:
        # Mock Mode
        print(f"TELEGRAM ALERT: {message}")
    else:
        # Async ارسال واقعی
        asyncio.run(_send_async(message))


async def _send_async(message: str):
    """
    Coroutine برای ارسال پیام واقعی تلگرام.
    """
    try:
        await bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
    except Exception as e:
        print(f"Error sending Telegram message: {e}")

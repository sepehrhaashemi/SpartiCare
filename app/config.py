import os
from dotenv import load_dotenv

# بارگذاری متغیرهای فایل .env
load_dotenv()

# توکن ربات تلگرام
BOT_TOKEN = os.getenv("BOT_TOKEN")

# بررسی وجود توکن
if not BOT_TOKEN:
    raise ValueError(
        "BOT_TOKEN پیدا نشد. لطفاً فایل .env را بررسی کنید."
    )
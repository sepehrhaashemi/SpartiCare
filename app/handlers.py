from telegram import Update
from telegram.ext import ContextTypes, CommandHandler


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام سپهر 👋\n\n"
        "به SpartiCare خوش آمدی.\n"
        "از امروز من وضعیت تزریق، گزارش‌های هفتگی و ویس‌های تو را مدیریت می‌کنم."
    )


async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📝 ثبت گزارش هفتگی\n\n"
        "لطفاً اطلاعات را به شکل زیر ارسال کن:\n\n"
        "وزن: 92\n"
        "دوز: 2.5\n"
        "عوارض: تهوع کم\n"
        "ورزش: 5 جلسه\n"
        "توضیحات: احساس خوب"
    )


def register_handlers(application):
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("report", report))
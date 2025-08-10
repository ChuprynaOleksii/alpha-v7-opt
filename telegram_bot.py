from telegram import Update, Bot
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from report_generator import generate_monthly_report
from diagnostics import check_system_health as run_diagnostics
import config
from pytz import timezone

async def test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = run_diagnostics()
    await context.bot.send_message(chat_id=update.effective_chat.id, text=result)

async def report(update: Update, context: ContextTypes.DEFAULT_TYPE):
    report_text = generate_monthly_report()
    await context.bot.send_message(chat_id=update.effective_chat.id, text=report_text)

def start_bot():
    app = ApplicationBuilder().token(config.BOT_TOKEN).timezone(timezone("Europe/Kyiv")).build()

    app.add_handler(CommandHandler("test", test))
    app.add_handler(CommandHandler("report", report))

    print("✅ Telegram бот запущено")
    app.run_polling()
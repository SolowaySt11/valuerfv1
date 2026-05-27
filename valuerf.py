from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8847119724:AAGudqiuhIdAoehPBwTCnJKywUmeoKxb7_E"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💱 *Валютный бот*\n\n"
        "/usd — курс доллара\n"
        "/eur — курс евро\n"
        "/cny — курс юаня\n"
        "/help — помощь",
        parse_mode="Markdown"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Просто отправь /usd, /eur или /cny")

async def usd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Курс доллара скоро появится ⏳")

async def eur(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Курс евро скоро появится ⏳")

async def cny(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Курс юаня скоро появится ⏳")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("usd", usd))
    app.add_handler(CommandHandler("eur", eur))
    app.add_handler(CommandHandler("cny", cny))
    
    print("Бот запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
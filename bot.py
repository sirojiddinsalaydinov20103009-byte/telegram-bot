from telegram.ext import Application, CommandHandler


async def start(update, context):
    await update.message.reply_text("Salom! Botimiz ishlamoqda.")


if name == 'main':
    application = Application.builder().token("8754872437:AAEn57HM3mRGijDeswRXbpewuevatpUOy").build()
    application.add_handler(CommandHandler("start", start))
    application.run_polling()

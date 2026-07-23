import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()

# Проценты
percentages = {
    'exchange': 10,
    'tax': 4,
    'manager': 20,
    'developers': 40
}

def calculate_salary(price):
    """Расчет зарплат"""
    percent_exchange = price * (percentages['exchange'] / 100)
    remaining = price - percent_exchange
    percent_tax = remaining * (percentages['tax'] / 100)
    percent_manager = remaining * (percentages['manager'] / 100)
    percent_developers = remaining * (percentages['developers'] / 100)   
    percent_owner = remaining - (percent_tax + percent_manager + percent_developers)
    
    tax_msg = f"Открой в приложении мой налог сделку на сумму {remaining} ₽, я тебе сейчас пришлю на карту {percent_tax:.2f} ₽"
    
    result = (
        f"РАСЧЕТ ЗАРПЛАТ\n"
        f"{'='*30}\n"
        f"💰 TOTAL = {price} - {percent_exchange:.2f} = {remaining:.2f} ₽\n"
        f"{'='*30}\n\n"
        f"Налог биржи 10% = {percent_exchange:.2f} ₽\n"
        f"Налог самозанятого 4% = {percent_tax:.2f} ₽\n"
        f"Выплата менеджеру 20% = {percent_manager:.2f} ₽\n"
        f"Выплата разработчикам 40% = {percent_developers:.2f} ₽\n"
        f"Выплата лиду = {percent_owner:.2f} ₽\n"
        f"\n{'='*30}\n"
        f"📋 {tax_msg}"
    )
    return result

async def start(update, context):
    await update.message.reply_text(
        "👋 Привет!\n"
        "Отправь мне цену и я все рассчитаю\n"
        "Пример: 35000"
    )

async def handle_message(update, context):
    try:
        price = float(update.message.text.replace(',', '.'))
        if price <= 0:
            await update.message.reply_text("❌ Цена должна быть больше 0!")
            return
        
        result = calculate_salary(price)
        await update.message.reply_text(result)
        
    except:
        await update.message.reply_text("❌ Отправь число! Пример: 35000")

TOKEN = os.getenv('TOKEN')

if not TOKEN:
    raise ValueError("❌ Токен не найден! Создай файл .env с переменной TOKEN")

# Запуск
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("🤖 Бот запущен!")
app.run_polling()
import os
import threading
from flask import Flask
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ================== توكن البوت ==================
TOKEN ="8707152569:AAGfuL2VhiHX-NzioW-zr6DbwxW0qRdg_EA"

# ================== أوامر البوت ==================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """أمر /start"""
    await update.message.reply_text(
        "🎉 أهلاً بك في بوتي الجديد! 🎉\n\n"
        "أنا بوت بسيط وسريع.\n"
        "اكتب لي:\n"
        "• مرحباً\n"
        "• كيف حالك\n"
        "• شكراً"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """الرد على الرسائل"""
    text = update.message.text.strip()
    user = update.message.from_user.first_name
    
    # قائمة الردود السريعة
    if text == "مرحباً" or text == "هلا":
        await update.message.reply_text(f"وعليكم السلام {user}! كيف حالك؟ 😊")
    
    elif text == "كيف حالك" or text == "شخبارك":
        await update.message.reply_text("الحمد لله بخير، وأنت؟ 🤍")
    
    elif text == "شكراً" or text == "شكرا":
        await update.message.reply_text("عفواً 🤍 نورتني")
    
    elif text == "السلام عليكم":
        await update.message.reply_text("وعليكم السلام ورحمة الله وبركاته 🌸")
    
    else:
        await update.message.reply_text(f"قلت: {text}\n\nجرب تكتب: مرحباً أو كيف حالك")

# ================== تشغيل البوت ==================
def run_bot():
    """تشغيل البوت في خلفية"""
    app_bot = Application.builder().token(TOKEN).build()
    app_bot.add_handler(CommandHandler("start", start))
    app_bot.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🤖 البوت شغال...")
    app_bot.run_polling()

# ================== موقع Flask (لـ Render) ==================
flask_app = Flask(__name__)

@flask_app.route('/')
def home():
    return "🤖 البوت شغال بنجاح!"

@flask_app.route('/health')
def health():
    return "OK", 200

# ================== تشغيل البوت والموقع معاً ==================
if __name__ == "__main__":
    # تشغيل البوت في خيط منفصل
    bot_thread = threading.Thread(target=run_bot)
    bot_thread.start()
    
    # تشغيل موقع Flask
    port = int(os.environ.get('PORT', 5000))
    flask_app.run(host='0.0.0.0', port=port)

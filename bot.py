import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = os.environ["TOKEN"]

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")
    def log_message(self, *args):
        pass

def keep_alive():
    port = int(os.environ.get("PORT", "10000"))
    HTTPServer(("0.0.0.0", port), HealthHandler).serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلا! أنا البوت بتاعك")

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if "سلام" in text:
        await update.message.reply_text("وعليكم السلام!")
    elif "ازيك" in text:
        await update.message.reply_text("الحمد لله، إنتي عاملة إيه؟")
    else:
        await update.message.reply_text("مش فاهم قصدك")

threading.Thread(target=keep_alive, daemon=True).start()

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
import yt_dlp
import os

# 💬 Función para descargar el video
async def descargar_video(url):
    ydl_opts = {
        'outtmpl': 'video.%(ext)s',
        'format': 'mp4',
        'quiet': True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)

# 💬 Cuando alguien manda un enlace
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    await update.message.reply_text("Descargando el video... espera un momento ⏳")
    try:
        video = await descargar_video(url)
        await update.message.reply_video(open(video, 'rb'))
        os.remove(video)
    except Exception as e:
        await update.message.reply_text(f"⚠️ No pude descargar el video: {e}")

# 💬 Conecta el bot con tu token
app = ApplicationBuilder().token("8467034918:AAHl5lLqwP28xJoNQgtKY96YqO2ZqPigvxA").build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
print("✅ Bot iniciado y escuchando mensajes en Telegram...")
app.run_polling()

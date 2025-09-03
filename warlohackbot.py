import os
import yt_dlp
import telebot
import requests

BOT_TOKEN = "7997474457:AAHLNoe7S2ZBlGueV8qYvVp5BF8R431E4NU"
bot = telebot.TeleBot(BOT_TOKEN)

# YouTube/Instagram videoni yuklab olish funksiyasi
def download_video(url, filename="video.mp4"):
    ydl_opts = {
        "format": "best",
        "outtmpl": filename,
        "quiet": True
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return filename

# /start komandasi
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Salom! WARLOMAN 🎬 Menga YouTube yoki Instagram link yubor, men videoni yuklab beraman.")

# Link yuborilganda
@bot.message_handler(func=lambda m: True)
def handle_url(message):
    url = message.text.strip()
    if url.startswith("http"):
        bot.reply_to(message, "⏳ Video yuklanmoqda, biroz kuting...")

        try:
            filename = download_video(url)
            with open(filename, "rb") as video:
                bot.send_video(message.chat.id, video)
            os.remove(filename)
        except Exception as e:
            bot.reply_to(message, f"❌ Xatolik: {e}")
    else:
        bot.reply_to(message, "Iltimos, to‘g‘ri link yuboring (YouTube yoki Instagram).")

print("Bot ishga tushdi...")
bot.infinity_polling()

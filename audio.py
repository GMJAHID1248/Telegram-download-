import telebot
import yt_dlp
import os
import time
import threading

TOKEN = "8633579824:AAFbLRuTi9aTYGQ1MO7WeGmMWpFstmLy1LQ"
bot = telebot.TeleBot(TOKEN)

# ===== AUTO DELETE =====
def auto_delete(chat_id, msg_id, delay=5):
    def delete():
        time.sleep(delay)
        try:
            bot.delete_message(chat_id, msg_id)
        except:
            pass

    threading.Thread(target=delete).start()

# ===== START =====
@bot.message_handler(commands=['start'])
def start(m):
    name = m.from_user.first_name

    text = f"""👋 আসসালামু আলাইকুম {name}

📥 Supported:
🎵 TikTok
▶️ YouTube
📘 Facebook
📸 Instagram

🔗 শুধু ভিডিও লিংক পাঠান
🎧 আমি অডিও করে দিব

👨‍💻 Admin: @JAHIDVAI12
"""

    bot.reply_to(m, text)

# ===== CHECK LINK =====
def is_link(m):
    return m.text and m.text.startswith("http")

# ===== AUDIO DOWNLOAD =====
@bot.message_handler(func=is_link)
def download(m):
    url = m.text.strip()

    try:
        msg = bot.reply_to(m, "⏳ Downloading...")
        auto_delete(m.chat.id, msg.message_id, 5)

        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': '%(id)s.%(ext)s',
            'quiet': True,
            'noplaylist': True,
            'http_headers': {
                'User-Agent': 'Mozilla/5.0'
            },
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192'
            }]
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file = f"{info['id']}.mp3"

        with open(file, 'rb') as audio:
            bot.send_audio(
                m.chat.id,
                audio,
                reply_to_message_id=m.message_id
            )

        os.remove(file)

    except Exception as e:
        print(e)
        fail = bot.reply_to(m, "❌ Download failed")
        auto_delete(m.chat.id, fail.message_id, 5)

# ===== IGNORE OTHER =====
@bot.message_handler(func=lambda m: True)
def ignore(m):
    pass

# ===== RUN =====
print("Audio bot running...")
bot.infinity_polling()

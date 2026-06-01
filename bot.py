import telebot
import yt_dlp
import os
import time
import threading

TOKEN = "8758514021:AAHPQNlY7_anL-Ktst0N3jXoXnUMkyyk0hA"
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
🎬 আমি ভিডিও ডাউনলোড করে দিব

👨‍💻 Admin: @JAHIDVAI12
"""

    bot.reply_to(m, text)

# ===== CHECK LINK =====
def is_link(m):
    return m.text and m.text.startswith("http")

# ===== VIDEO DOWNLOAD =====
@bot.message_handler(func=is_link)
def download_video(m):
    url = m.text.strip()

    try:
        msg = bot.reply_to(m, "⏳ Downloading Video...")
        auto_delete(m.chat.id, msg.message_id, 5)

        ydl_opts = {
            'format': 'best',
            'outtmpl': '%(title)s.%(ext)s',
            'quiet': True,
            'noplaylist': True,
            'http_headers': {
                'User-Agent': 'Mozilla/5.0'
            }
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            file_path = ydl.prepare_filename(info)

        with open(file_path, 'rb') as video:
            bot.send_video(
                m.chat.id,
                video,
                caption="✅ Video Downloaded",
                reply_to_message_id=m.message_id
            )

        os.remove(file_path)

    except Exception as e:
        print(e)
        fail = bot.reply_to(m, "❌ Download Failed")
        auto_delete(m.chat.id, fail.message_id, 5)

# ===== IGNORE OTHER =====
@bot.message_handler(func=lambda m: True)
def ignore(m):
    pass

# ===== RUN =====
print("Video Bot Running...")
bot.infinity_polling()

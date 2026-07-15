import telebot
from telebot import types
from flask import Flask
import threading
import os

# ----------------- ပြင်ဆင်ရန် -----------------
BOT_TOKEN = "8842275295:AAHIHACzMRlbhE8fSJxxuFDAmvTKh0JQ1Mg"
ADMIN_GROUP_ID = -1004376603252
# --------------------------------------------

bot = telebot.TeleBot(BOT_TOKEN)
user_states = {}

# --- ရင်ဒါ (Render) Server အတွက် Dummy Web Server ဆောက်ခြင်း ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    # Render ကပေးမယ့် Port ကို ဖတ်ခိုင်းတာပါ
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
# --------------------------------------------------------

# (သင်၏ မူရင်း Bot Code များဖြစ်သော /start, /check စသည်တို့ကို ဒီနေရာတွင် ဒီအတိုင်း ပြန်ထည့်ပါ)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "မင်္ဂလာပါ...")

# ... (ကျန်တဲ့ ကုဒ်တွေအကုန် အောက်မှာ ဆက်ထည့်ထားပါ) ...


# ကုဒ်အောက်ဆုံးက bot.infinity_polling() နေရာတွင် အခုလို ပြင်ပါ
if __name__ == "__main__":
    # Flask Server ကို Background မှာ အရင် Run မယ်
    t = threading.Thread(target=run_flask)
    t.start()
    
    print("Bot စတင်အလုပ်လုပ်နေပါပြီ...")
    bot.infinity_polling()
import telebot
from telebot import types
from flask import Flask
import threading
import os

# ----------------- ပြင်ဆင်ရန် -----------------
BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
ADMIN_GROUP_ID = -100234567890
# --------------------------------------------

bot = telebot.TeleBot(BOT_TOKEN)
user_states = {}

# --- ရင်ဒါ (Render) Server အတွက် Dummy Web Server ဆောက်ခြင်း ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    # Render ကပေးမယ့် Port ကို ဖတ်ခိုင်းတာပါ
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)
# --------------------------------------------------------

# (သင်၏ မူရင်း Bot Code များဖြစ်သော /start, /check စသည်တို့ကို ဒီနေရာတွင် ဒီအတိုင်း ပြန်ထည့်ပါ)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "မင်္ဂလာပါ...")

# ... (ကျန်တဲ့ ကုဒ်တွေအကုန် အောက်မှာ ဆက်ထည့်ထားပါ) ...


# ကုဒ်အောက်ဆုံးက bot.infinity_polling() နေရာတွင် အခုလို ပြင်ပါ
if __name__ == "__main__":
    # Flask Server ကို Background မှာ အရင် Run မယ်
    t = threading.Thread(target=run_flask)
    t.start()
    
    print("Bot စတင်အလုပ်လုပ်နေပါပြီ...")
    bot.infinity_polling()


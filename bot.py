import os
import telebot
import google.generativeai as genai

# 1. SETUP - PASTE YOUR KEYS HERE
TELEGRAM_TOKEN = "8797471373:AAGXXnPJDVHstfwfYGxqLvPkyd0dL08WVfw"
GEMINI_KEY = "AIzaSyCMRyaCeLXzeX9olbz_yOqQRGrgNrf7Byk"

# 2. INITIALIZE AI & BOT
genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')
bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 3. SYSTEM INSTRUCTIONS (The "Brain")
SYSTEM_PROMPT = """
You are an expert tutor for Grade 12 students in Ethiopia. 
Always refer to the official Ethiopian Ministry of Education curriculum. 
Answer in a mix of Amharic and English (Ethlish) if helpful. 
Be encouraging and explain complex Math/Science problems step-by-step.
"""

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    welcome_text = "ሰላም! I am your EthioGrade 12 AI Tutor. 📚\nAsk me any question from your textbooks!"
    bot.reply_to(message, welcome_text)

@bot.message_handler(func=lambda message: True)
def chat_with_ai(message):
    try:
        # Show "typing" status to the user
        bot.send_chat_action(message.chat.id, 'typing')
        
        # Send user text to AI
        prompt = f"{SYSTEM_PROMPT}\nStudent Question: {message.text}"
        response = model.generate_content(prompt)
        
        # Reply to student
        bot.reply_to(message, response.text)
    except Exception as e:
        bot.reply_to(message, "Sorry, I'm having a connection issue. Please try again!")

print("Bot is running... Press Ctrl+C to stop.")
bot.infinity_polling()
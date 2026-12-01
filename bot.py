import telebot
from openai import OpenAI

TELEGRAM_TOKEN = "6307156179:AAHnknpLADuAqR888zm3FXtLxF9Z8_zBkks"
PROXYAPI_KEY = "sk-9EBhLaU6rs2kbFRHI6odQvLRfdDyi5uM"

client = OpenAI(
    api_key=PROXYAPI_KEY,
    base_url="https://api.proxyapi.ru/openai/v1"
)

bot = telebot.TeleBot(TELEGRAM_TOKEN)

@bot.message_handler(content_types=['text'])
def handle_message(message):
    bot.send_chat_action(message.chat.id, 'typing')

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Ты вежливый менеджер. Отвечай кратко, по делу, на 'Вы'."},
                {"role": "user", "content": message.text}
            ]
        )

        answer = response.choices[0].message.content
        bot.reply_to(message, answer)

    except Exception as e:
        bot.reply_to(message, "Извините, произошла ошибка. Попробуйте позже.")
        print(f"Ошибка: {e}")

print("Бот запущен и слушает сообщения...")
bot.infinity_polling()

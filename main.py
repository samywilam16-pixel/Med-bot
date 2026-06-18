import telebot
from fastapi_poe import PoeBot, run
from fastapi_poe.types import QueryRequest
from typing import AsyncIterable
from sse_starlette.sse import ServerSentEvent

# 1. توكن تيليجرام الخاص بك
TELEGRAM_TOKEN = "8854940228:AAHQQ2lgz7gsuMBAlhe..."
t_bot = telebot.TeleBot(TELEGRAM_TOKEN)

# 2. نص إخلاء المسؤولية الطبي لأمريكا
MEDICAL_DISCLAIMER = "\n\n---\n⚠️ *Disclaimer: For educational reference only. Not medical advice.*"

# 3. منطق العمل مع موقع Poe
class MedAIBot(PoeBot):
    async def get_response(self, request: QueryRequest) -> AsyncIterable[ServerSentEvent]:
        user_message = request.query[-1].content
        ai_response = f"Hello from AuraMed AI. Processing clinical data for: {user_message}"
        yield self.text_event(ai_response + MEDICAL_DISCLAIMER)

# 4. منطق العمل مع تيليجرام
@t_bot.message_handler(func=lambda message: True)
def reply_telegram(message):
    ai_response = f"Hello from AuraMed AI on Telegram. Processing: {message.text}"
    t_bot.reply_to(message, ai_response + MEDICAL_DISCLAIMER)

# تشغيل السيرفر وربطه بـ Poe
if __name__ == "__main__":
    # تم وضع الـ Access key الخاص بك من موقع Poe هنا جاهزاً
    run(MedAIBot(), api_key="ilBOSy6T1M0EWs9lxwxNAH08DfoJwf9k")

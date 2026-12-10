import os
from dotenv import load_dotenv
from google import genai

# 1. تحميل المتغيرات من ملف .env إلى بيئة النظام
load_dotenv()

# 2. جلب المفتاح السري من البيئة والتحقق من وجوده
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ لم يتم العثور على GEMINI_API_KEY في ملف .env")

# 3. تهيئة عميل (Client) الاتصال بـ Gemini
client = genai.Client(api_key=api_key)

# 4. إعداد الرسالة المرسلة للنموذج
prompt = "مرحباً، أنا أتعلم هندسة تطبيقات الذكاء الاصطناعي. أعطني نصيحة واحدة قصيرة ومحفزة باللغة العربية."

# 5. إرسال الطلب والحصول على الاستجابة
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

# 6. طباعة الرد النصي من النموذج
print("🤖 رد Gemini:")
print(response.text)




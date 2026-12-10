from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from google import genai

# تحميل المتغيرات من ملف .env
load_dotenv()

# إنشاء تطبيق FastAPI
app = FastAPI()

# تهيئة عميل Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ لم يتم العثور على GEMINI_API_KEY في ملف .env")

client = genai.Client(api_key=api_key)

# نموذج Pydantic للتحقق من البيانات
class QuestionRequest(BaseModel):
    question: str
    max_length: int = 500

# Endpoint الرئيسي للرد على الأسئلة
@app.post("/ask")
def ask_question(request: QuestionRequest):
    # التحقق من طول السؤال
    if len(request.question) > request.max_length:
        return {"error": f"السؤال طويل جداً! الحد الأقصى هو {request.max_length} حرف."}
    
    try:
        # إرسال السؤال إلى Gemini
        response = client.models.generate_content(
                 model="gemini-3.5-flash-lite",
                 contents=request.question
        )
        
        # إرجاع الرد المنظم
        return {
            "question": request.question,
            "answer": response.text,
            "status": "success"
        }
    
    except Exception as e:
        # التعامل مع أخطاء API
        return {"error": f"حدث خطأ في الاتصال بـ Gemini: {str(e)}"}

# Endpoints إضافية للتجربة
@app.get("/")
def read_root():
    return {"message": "مرحباً! API الخاص بي يعمل بنجاح 🎉"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"أهلاً بك يا {name}!"}
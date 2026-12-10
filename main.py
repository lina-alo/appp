from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from google import genai

# 1. تحميل المتغيرات من ملف .env
load_dotenv()

# 2. إنشاء تطبيق FastAPI (يجب أن يكون في الأعلى!)
app = FastAPI()

# 3. إضافة CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. تهيئة عميل Gemini
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("❌ لم يتم العثور على GEMINI_API_KEY في ملف .env")

client = genai.Client(api_key=api_key)

# 5. نموذج Pydantic للتحقق من البيانات
class QuestionRequest(BaseModel):
    question: str
    max_length: int = 500

# 6. Endpoint الرئيسي للرد على الأسئلة (async)
@app.post("/ask")
async def ask_question(request: QuestionRequest):
    if len(request.question) > request.max_length:
        return {"error": f"السؤال طويل جداً! الحد الأقصى هو {request.max_length} حرف."}
    
    system_instruction = """
    أنت مساعد ذكاء اصطناعي متخصص في البرمجة وتطوير البرمجيات.
    - أجب باختصار ووضوح.
    - استخدم أمثلة عملية عند الإمكان.
    - إذا لم تكن متأكداً من الإجابة، قل "لا أعرف" بدلاً من الاختراع.
    """
    
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[
                {"role": "user", "parts": [{"text": request.question}]}
            ],
            config={
                "system_instruction": system_instruction
            }
        )
        
        return {
            "question": request.question,
            "answer": response.text,
            "status": "success",
            "model": "gemini-3.5-flash-lite"
        }
    
    except Exception as e:
        return {
            "question": request.question,
            "answer": "عذراً، حدث خطأ في الاتصال بالذكاء الاصطناعي. يرجى المحاولة لاحقاً.",
            "status": "error",
            "error_details": str(e),
            "model": "fallback"
        }

# 7. Endpoints إضافية
@app.get("/")
def read_root():
    return {"message": "مرحباً! API الخاص بي يعمل بنجاح 🎉"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"أهلاً بك يا {name}!"}

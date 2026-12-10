from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "مرحباً! API الخاص بي يعمل بنجاح 🎉"}

def test_ask_question():
    response = client.post("/ask", json={
        "question": "ما هو الذكاء الاصطناعي؟",
        "max_length": 500
    })
    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert data["status"] == "success"
    assert "model" in data

def test_ask_question_invalid():
    response = client.post("/ask", json={
        "question": 12345
    })
    assert response.status_code == 422

def test_ask_question_with_system_instruction():
    response = client.post("/ask", json={
        "question": "اشرح لي Python باختصار",
        "max_length": 500
    })
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "success"
    assert "Python" in data["answer"]
    
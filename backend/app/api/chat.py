from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
import requests
import json
from app.db.session import get_db
from app.core.config import settings
from app.models.user import User

router = APIRouter(prefix="/chat", tags=["AI Chat"])

@router.post("")
async def chat_with_ai(prompt: str, db: Session = Depends(get_db)):
    # We use a hardcoded ID for your messages so the database still works
    DEFAULT_USER_ID = 1 
    
    api_key = settings.GROQ_API_KEY
    if not api_key:
        raise HTTPException(status_code=500, detail="AI Key missing")

    try:
        payload = json.dumps({
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "system", "content": "You are MindMate, a compassionate wellness assistant."},
                {"role": "user", "content": prompt}
            ]
        })
        
        headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
        response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, data=payload)
        
        ai_reply = response.json()['choices'][0]['message']['content']
        return {"reply": ai_reply}

    except Exception:
        raise HTTPException(status_code=500, detail="AI Brain Error")
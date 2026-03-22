from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Request(BaseModel):
    text: str

@app.post("/scan")
def scan(req: Request):
    text = req.text.lower()

    if "win" in text or "otp" in text or "prize" in text or "bank" in text:
        return {
            "result": "🚨 HIGH SCAM",
            "score": 80
        }

    return {
        "result": "✅ SAFE",
        "score": 10
    }

import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

DB = "messages.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            message_id TEXT PRIMARY KEY,
            sender TEXT NOT NULL,
            body TEXT NOT NULL,
            received_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()

init_db()
app = FastAPI()

class IncomingSMS(BaseModel):
    message_id: str
    sender: str
    body: str

def send_reply(to, text):
    # stands in for a real SMS provider like Twilio
    print(f"REPLY SENT to {to}: {text}")

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/sms")
def receive_sms(sms: IncomingSMS):
    conn = sqlite3.connect(DB)
    try:
        conn.execute(
            "INSERT INTO messages (message_id, sender, body) VALUES (?, ?, ?)",
            (sms.message_id, sms.sender, sms.body),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return {"status": "duplicate", "message_id": sms.message_id}
    finally:
        conn.close()

    send_reply(sms.sender, "Thanks for your message, we'll get back to you shortly.")
    return {"status": "processed", "message_id": sms.message_id}
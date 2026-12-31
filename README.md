# SMS Dedupe Webhook

A small FastAPI service that receives incoming SMS webhooks and never replies to the same message twice.

## Run it

    pip install -r requirements.txt
    uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs and POST to /sms.

## How it prevents double replies

WRITE YOUR OWN 3-4 SENTENCES HERE

## Notes

- Uses SQLite for simplicity. In production this would be Postgres (for example Supabase) with the same unique constraint.
- send_reply() is a stub that prints. A real version would call an SMS provider.

# SMS Dedupe Webhook

A small FastAPI service that receives incoming SMS webhooks and never replies to the same message twice.

## Run it

    pip install -r requirements.txt
    uvicorn main:app --reload
    python race_test.py

Then open http://127.0.0.1:8000/docs and POST to /sms.

## How it prevents double replies

Each incoming SMS carries a unique message_id from the provider. Now,we store every message in a table where message_id is the PRIMARY KEY, so that the database on its own refuses to save the same ID twice. The service inserts the message first and only sends a reply if the insert succeeds. If the insert fails with an IntegrityError, it returns "duplicate" without replying. Because the check and the insert are one database operation, two identical requests arriving at the same time can't both get through.

## Notes

- Uses SQLite for simplicity. In production this would be Postgres (for example Supabase) with the same unique constraint.
- send_reply() is a stub that prints. A real version would call an SMS provider.

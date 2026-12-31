\# SMS Dedupe Webhook



A small FastAPI service that receives incoming SMS webhooks and never replies to the same message twice.



\## Run it

pip install -r requirements.txt

uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs and POST to /sms.



\## How it prevents double replies

\[Write 3-4 sentences in your own words: why the PRIMARY KEY on message\_id stops a second reply, and why the message is saved before the reply is sent.]



\## Notes

\- Uses SQLite for simplicity. In production this would be Postgres (e.g. Supabase) with the same unique constraint.

\- send\_reply() is a stub that prints; a real version would call an SMS provider.


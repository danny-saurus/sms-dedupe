import threading, time, requests

URL = "http://127.0.0.1:8000/sms"
payload = {"message_id": f"race-{int(time.time())}", "sender": "+911234567890", "body": "race test"}
results = []
barrier = threading.Barrier(10)

def fire():
    barrier.wait()  # all 10 threads send at the same moment
    r = requests.post(URL, json=payload)
    try:
        results.append(r.json().get("status", r.text))
    except Exception:
        results.append(r.text)

threads = [threading.Thread(target=fire) for _ in range(10)]
for t in threads: t.start()
for t in threads: t.join()

print(results)
print("processed:", results.count("processed"), "| duplicate:", results.count("duplicate"))
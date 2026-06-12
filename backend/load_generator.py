import httpx
import random
import time
import uuid

API_URL = "http://localhost:8000/api/v1/events"

USER_POOL = [str(uuid.uuid4()) for _ in range(50)]

EVENTS = ["login", "view_profile", "send_message", "create_post", "report_user"]
DEVICES = ["iphone_13", "pixel_6", "windows_chrome", "mac_safari"]
IPS = ["192.168.1." + str(i) for i in range(1, 20)]

def generate_traffic():
    print(f"Starting Real-Time Load Generator targeting {API_URL}")
    while True:
        user_id = random.choice(USER_POOL)
        
        # Simulate "Bot" behavior for some users
        if random.random() < 0.1:
            # High frequency burst
            for _ in range(5):
                send_event(user_id, "spam_message")
        else:
            send_event(user_id, random.choice(EVENTS))
        
        time.sleep(random.uniform(0.1, 0.5))

def send_event(user_id, event_type):
    payload = {
        "user_id": user_id,
        "event_type": event_type,
        "ip_address": random.choice(IPS),
        "device_id": random.choice(DEVICES),
        "session_id": str(uuid.uuid4()),
        "metadata": {}
    }
    try:
        resp = httpx.post(API_URL, json=payload)
        print(f"[{resp.status_code}] Sent {event_type} for {user_id[:8]}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    generate_traffic()

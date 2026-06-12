import requests
import time
import random
import uuid
from concurrent.futures import ThreadPoolExecutor

BASE_URL = "http://localhost:8000/api/v1"

def send_event(user_id, event_type, ip, device):
    payload = {
        "user_id": user_id,
        "event_type": event_type,
        "ip_address": ip,
        "device_id": device,
        "metadata": {"content_len": random.randint(10, 200)}
    }
    try:
        resp = requests.post(f"{BASE_URL}/events", json=payload)
        print(f"Sent {event_type} for {user_id}: {resp.status_code}")
    except Exception as e:
        print(f"Error: {e}")

def simulate_sybil_attack():
    print(">>> Simulating Sybil Attack (Shared IP Cluster)...")
    attacker_ip = "192.168.1.250" # Malicious IP
    users = [f"bot_{uuid.uuid4().hex[:6]}" for _ in range(20)]
    
    # All bots login from same IP
    for u in users:
        send_event(u, "login", attacker_ip, f"device_{u}")
        time.sleep(0.1)

def simulate_spam_wave():
    print(">>> Simulating Spam Wave (High Velocity)...")
    spammer_id = "spammer_king_01"
    spammer_ip = "10.0.0.99"
    
    # Send 50 messages in 5 seconds
    for _ in range(50):
        send_event(spammer_id, "post", spammer_ip, "device_spam_1")
        time.sleep(0.05)

def simulate_normal_traffic():
    print(">>> Simulating Normal Traffic...")
    for _ in range(10):
        uid = f"user_{random.randint(100, 200)}"
        send_event(uid, "login", f"10.0.0.{random.randint(1,50)}", f"dev_{uid}")
        time.sleep(0.5)

if __name__ == "__main__":
    print("Starting Sentinel Attack Simulator...")
    # Run in parallel
    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.submit(simulate_normal_traffic)
        executor.submit(simulate_sybil_attack)
        executor.submit(simulate_spam_wave)

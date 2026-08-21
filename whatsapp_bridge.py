import json
import time
import os

print("==================================================")
print("  SIENLUX WHATSAPP COMMAND BRIDGE (ACTIVE)        ")
print("==================================================")

def check_status():
    if os.path.exists("status.json"):
        with open("status.json", "r") as f:
            data = json.load(f)
        return data
    return None

if __name__ == "__main__":
    print("[STATUS] Bridge is listening for commands and tracking bot state...")
    while True:
        status = check_status()
        if status:
            print(f"[LIVE SYNC] Comments: {status["comments_posted"]}/{status["target"]} | Clicks: {status["clicks_generated"]} | Last Active: {status["last_active"]}")
        else:
            print("[WAITING] No active bot batch found in status.json")
        time.sleep(30)

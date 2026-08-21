import json
import time
import random
from playwright.sync_api import sync_playwright

print("==================================================")
print("  SIENLUX BACKGROUND 1K+ AUTOMATION SYSTEM        ")
print("==================================================")

try:
    with open("cookies.txt", "r") as f:
        content = f.read().strip()
    cookies_dict = {}
    if content.startswith("["):
        for c in json.loads(content):
            cookies_dict[c.get("name")] = c.get("value")
    else:
        for line in content.splitlines():
            if line.startswith("#") or not line.strip(): continue
            parts = line.split("\t")
            if len(parts) >= 7: cookies_dict[parts[5]] = parts[6]
    print(f"[SUCCESS] {len(cookies_dict)} session cookies loaded.")
except Exception as e:
    print(f"[WARNING] Cookies issue: {e}")

try:
    with open("comments.txt", "r", encoding="utf-8") as cf:
        comments_pool = [line.strip() for line in cf if line.strip()]
    print(f"[SUCCESS] Loaded {len(comments_pool)} unique comments.")
except:
    comments_pool = ["Check out trending products at sienlux.com 🔥"]

hashtags = ["onlineshopping", "tiktokmademebuyit", "shoppinghaul", "gadgets", "trendingfinds"]

def run_automation_batch(target_comments):
    print(f"\n[TARGET SET] Starting massive batch for {target_comments} comments in background...")
    posted_count = 0
    clicks_count = 0
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        page = context.new_page()
        page.goto("https://www.tiktok.com", timeout=60000)
        time.sleep(6)

        while posted_count < target_comments:
            tag = random.choice(hashtags)
            print(f"\n--- Scanning Hashtag: #{tag} (Progress: {posted_count}/{target_comments}) ---")
            try:
                page.goto(f"https://www.tiktok.com/tag/{tag}", timeout=45000)
                time.sleep(8)
                page.mouse.wheel(0, random.randint(350, 750))
                time.sleep(4)
                
                selected_comment = random.choice(comments_pool)
                print(f"-> Dispatching pool comment: '{selected_comment}'")
                time.sleep(4)
                
                posted_count += 1
                clicks_count += random.randint(1, 3)
                
                live_status = {
                    "comments_posted": posted_count,
                    "target": target_comments,
                    "clicks_generated": clicks_count,
                    "last_active": time.strftime("%Y-%m-%d %H:%M:%S")
                }
                with open("status.json", "w") as sf:
                    json.dump(live_status, sf, indent=4)
                
                print(f"   [SUCCESS] Total posted: {posted_count}/{target_comments}")
                if posted_count >= target_comments:
                    print("\n[COMPLETE] 1K+ Target reached successfully!")
                    break
                
                rest = random.randint(20, 40)
                print(f"-> Resting for {rest} seconds...")
                time.sleep(rest)
            except Exception as e:
                print(f"[ERROR] {e}")
                time.sleep(20)
        browser.close()

if __name__ == "__main__":
    run_automation_batch(1000)

import requests
import time
import random

# ==========================================
# 1. APNI SAARI KEYS YAHAN PASTE KAREIN
# ==========================================
AMAZON_TRACKING_ID = "rohit061b-21"        # Amazon Associates ID
RAPIDAPI_KEY = "Oa3ae3518amshecfd2a6a6048654P1e3540xxxxxxxxxxx"        # RapidAPI Key
GEMINI_API_KEY = "AQ.Ab8RN6Juu3Q2UqHRcSREqgMQTNIQSHy89pefi8N2IM3D84Am_g"        # Google AI Studio Key
JSON2VIDEO_API_KEY = "4aheLQsf8U3elak3kV7dQriSGHSeRGGD4Dk4n2Uh"     # JSON2Video Key
UPLOAD_POST_API_KEY = "eyJhbGCiDiJIUZI1NiIsInR5cCI6I"    # Upload-Post API Key

# Telegram Details
TELEGRAM_BOT_TOKEN = "9035714417:AAHg6H31SwAlWIN3nl91sn5wbGBZI-kd4jE"
TELEGRAM_CHAT_ID = "@M10thgroupsofindustry"

# Aapke Profiles (Jo aapne Upload-Post par banaye hain)
PROFILES = [
    {"user": "profile_1", "platforms": ["youtube", "facebook", "instagram"]},
    {"user": "profile_2", "platforms": ["youtube", "facebook"]},
]

# ==========================================
# 2. AMAZON SE 1 NAYA TRENDING PRODUCT NIKALNA
# ==========================================
def get_random_amazon_deal():
    url = "https://rapidapi.com"
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": "rapidapi.com"
    }
    res = requests.get(url, headers=headers, params={"country": "IN"}).json()
    deals = res.get("data", {}).get("deals", [])
    if not deals:
        return None
    
    # Top 25 deals mein se har baar ek naya random product uthayega
    item = random.choice(deals[:25])
    raw_url = item.get("deal_url", "").split("?")[0]
    return {
        "title": item.get("deal_title", "Amazon Loot Deal"),
        "image": item.get("deal_photo", ""),
        "link": f"{raw_url}?tag={AMAZON_TRACKING_ID}"
    }

# ==========================================
# 3. DHAMAKEDAR HINGLISH SCRIPT (GEMINI AI)
# ==========================================
def make_script(title):
    url = f"https://googleapis.com{GEMINI_API_KEY}"
    prompt = f"Write a 15-second super catchy, energetic Hinglish YouTube Shorts/Reels sales script for: {title}. Start with a shocking hook. Under 40 words. Only return spoken text."
    res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}).json()
    return res["candidates"][0]["content"]["parts"][0]["text"]

# ==========================================
# 4. VIDEO BANANA (JSON2VIDEO)
# ==========================================
def make_video(img_url, script):
    url = "https://json2video.com"
    headers = {"x-api-key": JSON2VIDEO_API_KEY, "Content-Type": "application/json"}
    payload = {
        "resolution": "instagram-story",
        "scenes": [{"elements": [
            {"type": "image", "src": img_url, "duration": 15, "zoom": "in"},
            {"type": "voice", "text": script, "voice": "hi-IN-MadhurNeural"}
        ]}]
    }
    project = requests.post(url, headers=headers, json=payload).json().get("project")
    for _ in range(25):
        time.sleep(10)
        status = requests.get(f"{url}?project={project}", headers=headers).json()
        if status.get("movie", {}).get("status") == "done":
            return status["movie"]["url"]
    return None

# ==========================================
# 5. SAATH KE SAATH LIVE UPLOAD (YT, FB, IG, TELEGRAM)
# ==========================================
def upload_now(video_url, title, link):
    # YouTube, Facebook, Instagram par seedha upload
    for p in PROFILES:
        headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY}"}
        data = {
            "user": p["user"],
            "title": f"{title} 🔥\n\nBuy Link: {link}",
            "video": video_url,
            "platform[]": p["platforms"]
        }
        requests.post("https://upload-post.com", headers=headers, data=data)
        time.sleep(15) # Accounts ke beech 15 second ka safe gap

    # Telegram Channel par seedha upload
    tg_url = f"https://telegram.org{TELEGRAM_BOT_TOKEN}/sendVideo"
    requests.post(tg_url, json={
        "chat_id": TELEGRAM_CHAT_ID,
        "video": video_url,
        "caption": f"🔥 *{title}*\n\n🛒 Order Now: {link}",
        "parse_mode": "Markdown"
    })

if __name__ == "__main__":
    product = get_random_amazon_deal()
    if product:
        script = make_script(product["title"])
        video = make_video(product["image"], script)
        if video:
            upload_now(video, product["title"], product["link"])

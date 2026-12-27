import requests
import time
import random

# ==========================================
# 1. APNI SAARI KEYS YAHAN PASTE KAREIN
# ==========================================
AMAZON_TRACKING_ID = "rohit061b-21"   # Amazon Associates ID
RAPIDAPI_KEY = "0a3ae3518amshecfd2a6a6048654p1e3540..."     # RapidAPI Key
GEMINI_API_KEY = "AQ.Ab8RN6Juu3Q2UqHRcSREqgMQTNIQSHy89pefi8N2IM3D84Am_g"        # Google AI Studio Key 
JSON2VIDEO_API_KEY = "4aheLQsf8U3elak3kV7dQriSGHSeRGGD4Dk4n2Uh"   # JSON2Video Key
UPLOAD_POST_API_KEY = "eyJhbGCiOiJIUzI1NiIsInR5cCI6I"    # Upload-Post API 
#Telegram Details
TELEGRAM_BOT_TOKEN = "9035714417:AAHg6HB1SwAlWlN3nl91sm5WbGBZI-kd4jE"
TELEGRAM_CHAT_ID = "@Arohi_Affiliate_marketing_bot”

# Aapke Profiles
PROFILES = [
    {"user": "profile_1", "platforms": ["youtube", "facebook", "instagram"]},
    {"user": "profile_2", "platforms": ["youtube", "facebook"]},
]

# ==========================================
# 2. AMAZON SE TRENDING PRODUCT NIKALNA
# ==========================================
def get_random_amazon_deal():
    url = "https://rapidapi.com"
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY.strip(),
        "x-rapidapi-host": "rapidapi.com"
    }
    queries = ["smartwatch", "earbuds", "home gadgets", "kitchen tools", "mens shoes"]
    res = requests.get(url, headers=headers, params={"query": random.choice(queries), "country": "IN"})
    
    if res.status_code != 200:
        print("RapidAPI Error:", res.status_code, res.text)
        return None
        
    products = res.json().get("data", {}).get("products", [])
    if not products:
        print("No products found:", res.json())
        return None
        
    item = random.choice(products[:15])
    raw_url = item.get("product_url", "").split("?")[0]
    return {
        "title": item.get("product_title", "Amazon Best Seller"),
        "image": item.get("product_photo", ""),
        "link": f"{raw_url}?tag={AMAZON_TRACKING_ID.strip()}"
    }

# ==========================================
# 3. DHAMAKEDAR HINGLISH SCRIPT (GEMINI AI)
# ==========================================
def make_script(title):
    url = f"https://googleapis.com{GEMINI_API_KEY.strip()}"
    prompt = f"Write a 15-second super catchy, energetic Hinglish YouTube Shorts/Reels sales script for: {title}. Start with a shocking hook. Under 40 words. Only return spoken text."
    res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}).json()
    return res["candidates"][0]["content"]["parts"][0]["text"]

# ==========================================
# 4. VIDEO BANANA (JSON2VIDEO)
# ==========================================
def make_video(img_url, script):
    url = "https://json2video.com"
    headers = {"x-api-key": JSON2VIDEO_API_KEY.strip(), "Content-Type": "application/json"}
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
# 5. SAATH KE SAATH LIVE UPLOAD
# ==========================================
def upload_now(video_url, title, link):
    for p in PROFILES:
        headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY.strip()}"}
        data = {
            "user": p["user"],
            "title": f"{title} 🔥\n\nBuy Link: {link}",
            "video": video_url,
            "platform[]": p["platforms"]
        }
        res = requests.post("https://upload-post.com", headers=headers, data=data)
        print("Upload-Post:", res.text)
        time.sleep(15)

    tg_url = f"https://telegram.org{TELEGRAM_BOT_TOKEN.strip()}/sendVideo"
    tg_res = requests.post(tg_url, json={
        "chat_id": TELEGRAM_CHAT_ID.strip(),
        "video": video_url,
        "caption": f"🔥 *{title}*\n\n🛒 Order Now: {link}",
        "parse_mode": "Markdown"
    })
    print("Telegram:", tg_res.text)

if __name__ == "__main__":
    product = get_random_amazon_deal()
    if product:
        print("Product Found:", product["title"])
        script = make_script(product["title"])
        video = make_video(product["image"], script)
        if video:
            print("Video Created:", video)
            upload_now(video, product["title"], product["link"])

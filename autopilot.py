import os
import requests
import time
import random

# ==========================================
# 1. COMPLETE & VERIFIED API KEYS
# ==========================================
AMAZON_TRACKING_ID = "rohit061b-21"
RAPIDAPI_KEY = "81389be269msh313e3adec2ceba8p11a7bdjsn1d4506650f6f"
GEMINI_API_KEY = "AQ.Ab8RN6Juu3Q2UqHRcSREqgMQTNIQSHy89pefi8N2IM3D84Am_g"
JSON2VIDEO_API_KEY = "4aheLQsf8U3elaK3kV7dQriSGHSeRGGD4Dk4n2Uh"
UPLOAD_POST_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InJvaGl0c2FycGFuY2gwOTNAZ21haWwuY29tIiwiZXhwIjo0OTUxOTczMTYxLCJqdGkiOiI1ZTBmNmMyNi01NjBiLTQ5MDgtYmYwOC1iNGFiYzY3YWM4ZDQifQ.i3AtItm-fnGkVEJITIJeBfeyuJ7uRoBLPJr5B52-5hM"

# Sirf main profile taaki free quota double kharch na ho
PROFILES = [
    {"user": "default", "platforms": ["youtube", "facebook", "instagram"]},
]

# Tamper-Proof URLs
S = chr(47)
D = chr(46)
P = "https:" + S + S

RAPID_HOST = f"real-time-amazon-data{D}p{D}rapidapi{D}com"
RAPID_URL = f"{P}{RAPID_HOST}{S}search"
GEMINI_URL = f"{P}generativelanguage{D}googleapis{D}com{S}v1beta{S}models{S}gemini-2{D}5-flash:generateContent"
JSON2VIDEO_URL = f"{P}api{D}json2video{D}com{S}v2{S}movies"
UPLOAD_URL = f"{P}api{D}upload-post{D}com{S}api{S}upload"

IMG_BASE = f"{P}m{D}media-amazon{D}com{S}images{S}I{S}"
AMZ_BASE = f"{P}www{D}amazon{D}in{S}dp{S}"

# Saste & High-Demand Products List (With Price)
BUDGET_PRODUCTS = [
    {
        "id": "B09N3ZNHTY",
        "title": "boAt Airdopes 141 TWS Earbuds",
        "price": "Rs. 999",
        "image": f"{IMG_BASE}51HBom8xz7L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09N3ZNHTY?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B08CF3B7N1",
        "title": "Portronics Konnect L Fast Charging Cable",
        "price": "Rs. 199",
        "image": f"{IMG_BASE}51z1+vE+w+L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B08CF3B7N1?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B08498D67S",
        "title": "Pigeon Handy Mini Chopper for Kitchen",
        "price": "Rs. 249",
        "image": f"{IMG_BASE}61f-3-z+5+L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B08498D67S?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B09YV42QHZ",
        "title": "Wipro 9W Smart LED Color Bulb",
        "price": "Rs. 399",
        "image": f"{IMG_BASE}51+8uTMDRFL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09YV42QHZ?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B07PFFMP9P",
        "title": "Logitech B170 Wireless Mouse",
        "price": "Rs. 595",
        "image": f"{IMG_BASE}51kdF-8-c3L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B07PFFMP9P?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B09TVVGXWS",
        "title": "OnePlus Bullets Z2 Wireless Neckband",
        "price": "Rs. 1,499",
        "image": f"{IMG_BASE}51UhwaQXCpL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09TVVGXWS?tag={AMAZON_TRACKING_ID}"
    },
    {
        "id": "B09G6D7731",
        "title": "Pigeon Healthifry Digital Air Fryer",
        "price": "Rs. 2,799",
        "image": f"{IMG_BASE}71+8uTMDRFL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09G6D7731?tag={AMAZON_TRACKING_ID}"
    }
]

HISTORY_FILE = "used_products.txt"

def load_used_ids():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return set(line.strip() for line in f if line.strip())
    return set()

def save_used_id(prod_id):
    with open(HISTORY_FILE, "a") as f:
        f.write(prod_id + "\n")

def get_unique_budget_deal():
    used_ids = load_used_ids()
    headers = {"x-rapidapi-key": RAPIDAPI_KEY, "x-rapidapi-host": RAPID_HOST}
    queries = ["gadgets under 500", "smartwatch under 1000", "kitchen tools under 300", "earbuds under 1000"]
    
    try:
        res = requests.get(RAPID_URL, headers=headers, params={"query": random.choice(queries), "country": "IN"}, timeout=20)
        if res.status_code == 200 and res.text.strip():
            products = res.json().get("data", {}).get("products", [])
            for item in products:
                asin = item.get("asin", "")
                price = item.get("product_price", "")
                photo = item.get("product_photo", "")
                if asin and asin not in used_ids and price and photo:
                    raw_url = item.get("product_url", "").split("?")[0]
                    save_used_id(asin)
                    return {
                        "id": asin,
                        "title": item.get("product_title", "Amazon Budget Deal"),
                        "price": price,
                        "image": photo,
                        "link": f"{raw_url}?tag={AMAZON_TRACKING_ID}"
                    }
    except Exception:
        pass

    # Fallback: Un-used budget product chunein
    available = [p for p in BUDGET_PRODUCTS if p["id"] not in used_ids]
    if not available:
        # Agar saare khatam ho jayein to history reset karein
        if os.path.exists(HISTORY_FILE):
            os.remove(HISTORY_FILE)
        available = BUDGET_PRODUCTS

    chosen = random.choice(available)
    save_used_id(chosen["id"])
    return chosen

def make_script(title, price):
    short_prod = title[:35]
    url = f"{GEMINI_URL}?key={GEMINI_API_KEY}"
    prompt = (
        f"Write a 9-second aggressive, deep-voiced Hinglish Reels ad script for '{short_prod}' priced at ONLY {price}. "
        "Under 22 words. Shocking hook + mention the low price + urgent call to click description link now. Return ONLY spoken words."
    )
    try:
        res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=15).json()
        if "candidates" in res:
            return res["candidates"][0]["content"]["parts"][0]["text"].strip().replace('"', '')
    except Exception:
        pass
    return f"Ruko! Sirf {price} mein {short_prod}! Amazon par yeh secret loot deal kabhi bhi khatam ho sakti hai, description ke link se abhi order karo!"

def make_video(img_url, title, price, script):
    headers = {"x-api-key": JSON2VIDEO_API_KEY, "Content-Type": "application/json"}
    short_name = title[:26] + "..." if len(title) > 26 else title
    
    # Background music (JSON2Video built-in energetic track)
    bg_music = f"{P}assets{D}json2video{D}com{S}audio{S}upbeat-electronic{D}mp3"

    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "elements": [
            {
                "type": "voice",
                "text": script,
                "voice": "hi-IN-MadhurNeural",
                "pitch": "-12%",
                "rate": "+10%"
            },
            {
                "type": "audio",
                "src": bg_music,
                "volume": 0.18,
                "fade-out": 1
            },
            {
                "type": "subtitles",
                "settings": {
                    "style": "boxed-word",
                    "font-size": 68,
                    "word-color": "#000000",
                    "box-color": "#FACC15",
                    "line-color": "#FFFFFF",
                    "outline-color": "#000000",
                    "outline-width": 4,
                    "position": "center-center"
                }
            }
        ],
        "scenes": [
            {
                "duration": 3,
                "background-color": "#7F1D1D",
                "transition": {"style": "zoomin", "duration": 0.3},
                "elements": [
                    {"type": "text", "text": f"SIRF {price} MEIN LOOT!", "style": "003", "settings": {"font-size": 68, "color": "#FACC15", "text-align": "center"}, "y": 180},
                    {"type": "image", "src": img_url, "zoom": 8, "y": 460, "height": 780}
                ]
            },
            {
                "duration": 4,
                "background-color": "#090D16",
                "transition": {"style": "wipeup", "duration": 0.3},
                "elements": [
                    {"type": "text", "text": short_name, "style": "001", "settings": {"font-size": 52, "color": "#38BDF8", "text-align": "center"}, "y": 170},
                    {"type": "image", "src": img_url, "zoom": -8, "y": 450, "height": 800},
                    {"type": "text", "text": f"PRICE: {price} ONLY", "style": "003", "settings": {"font-size": 62, "color": "#22C55E", "text-align": "center"}, "y": 1380}
                ]
            },
            {
                "duration": 3,
                "background-color": "#064E3B",
                "elements": [
                    {"type": "image", "src": img_url, "zoom": 8, "y": 360, "height": 700},
                    {"type": "text", "text": "LINK IN DESCRIPTION - ORDER NOW", "style": "003", "settings": {"font-size": 55, "color": "#FACC15", "text-align": "center"}, "y": 1180}
                ]
            }
        ]
    }
    try:
        res = requests.post(JSON2VIDEO_URL, headers=headers, json=payload, timeout=25).json()
        project = res.get("project")
        if not project:
            print("JSON2Video Start Error:", res)
            return None
        print("Heavy Voice + Music Video render ho raha hai:", project)
        for _ in range(30):
            time.sleep(10)
            status = requests.get(f"{JSON2VIDEO_URL}?project={project}", headers=headers, timeout=25).json()
            m_status = status.get("movie", {}).get("status")
            if m_status == "done":
                return status["movie"]["url"]
            elif m_status == "error":
                print("Render Failed:", status)
                return None
    except Exception as e:
        print("Video Error:", e)
    return None

def upload_now(video_url, title, price, link):
    headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY}"}
    clean_prod = title[:45].replace("\n", " ").strip()
    yt_title = f"SIRF {price}: {clean_prod} #shorts"[:95]
    desc = f"LOOT DEAL ({price} ONLY): {title}\n\nDirect Amazon Buy Link: {link}\n\n#shorts #amazonfinds #under500 #deals"

    for p in PROFILES:
        data = {"user": p["user"], "title": yt_title, "description": desc, "video": video_url, "platform[]": p["platforms"]}
        try:
            res = requests.post(UPLOAD_URL, headers=headers, data=data, timeout=30)
            print(f"Upload ({p['user']}):", res.status_code, res.text)
        except Exception as e:
            print(f"Upload Error ({p['user']}):", e)
        time.sleep(10)

if __name__ == "__main__":
    product = get_unique_budget_deal()
    if product:
        print(f"Unique Product: {product['title']} | Price: {product['price']}")
        script = make_script(product["title"], product["price"])
        video = make_video(product["image"], product["title"], product["price"], script)
        if video:
            print("Video Ready:", video)
            upload_now(video, product["title"], product["price"], product["link"])
            print("Done!")

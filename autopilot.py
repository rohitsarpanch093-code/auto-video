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

PROFILES = [
    {"user": "default", "platforms": ["youtube", "facebook", "instagram"]},
    {"user": "Rohit", "platforms": ["youtube", "facebook", "instagram"]},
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

BACKUP_PRODUCTS = [
    {
        "title": "boAt Airdopes 141 TWS Earbuds",
        "image": f"{IMG_BASE}51HBom8xz7L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09N3ZNHTY?tag={AMAZON_TRACKING_ID}"
    },
    {
        "title": "Fire-Boltt Ninja Call Pro Smart Watch",
        "image": f"{IMG_BASE}61AHiYyu3ZL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B0BF57RN3K?tag={AMAZON_TRACKING_ID}"
    },
    {
        "title": "Pigeon Healthifry Digital Air Fryer",
        "image": f"{IMG_BASE}71+8uTMDRFL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09G6D7731?tag={AMAZON_TRACKING_ID}"
    },
    {
        "title": "OnePlus Bullets Z2 Wireless Neckband",
        "image": f"{IMG_BASE}51UhwaQXCpL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09TVVGXWS?tag={AMAZON_TRACKING_ID}"
    }
]

def get_random_amazon_deal():
    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY.strip(),
        "x-rapidapi-host": RAPID_HOST
    }
    queries = ["smartwatch", "earbuds", "home gadgets", "kitchen tools", "mens shoes"]
    try:
        res = requests.get(
            RAPID_URL,
            headers=headers,
            params={"query": random.choice(queries), "country": "IN"},
            timeout=25
        )
        if res.status_code == 200 and res.text.strip():
            products = res.json().get("data", {}).get("products", [])
            if products:
                item = random.choice(products[:15])
                raw_url = item.get("product_url", "").split("?")[0]
                return {
                    "title": item.get("product_title", "Amazon Best Seller"),
                    "image": item.get("product_photo", ""),
                    "link": f"{raw_url}?tag={AMAZON_TRACKING_ID.strip()}"
                }
    except Exception:
        pass
    return random.choice(BACKUP_PRODUCTS)

# ==========================================
# 2. ULTRA-FAST 10-SECOND PUNCHY SCRIPT
# ==========================================
def make_script(title):
    url = f"{GEMINI_URL}?key={GEMINI_API_KEY.strip()}"
    prompt = (
        f"Write a 9-second ultra-energetic, fast-paced Hinglish Reels/Shorts ad script for: {title}. "
        "Must be under 24 words so it finishes in 9 seconds! "
        "Start with a shocking hook, create instant FOMO, and tell them to click the description link right now. Return ONLY spoken words."
    )
    try:
        res = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=20
        )
        data = res.json()
        if "candidates" in data:
            return data["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception:
        pass

    punchy_scripts = [
        f"Ruko! Amazon par {title} ka price achanak gir gaya hai! Yeh loot deal sirf aaj ke liye hai, link description mein hai abhi check karo!",
        f"Bhai, itne saste mein {title} dobara nahi milega! Stock khatam hone se pehle description ke link par click karke abhi order karo!",
        f"Alert! {title} par ab tak ka sabse bada discount chal raha hai! Price badhne se pehle link description mein hai, jaldi loot lo!"
    ]
    return random.choice(punchy_scripts)

# ==========================================
# 3. 10-SECOND HIGH-VOLTAGE VIDEO (JSON2VIDEO)
# ==========================================
def make_video(img_url, title, script):
    headers = {
        "x-api-key": JSON2VIDEO_API_KEY.strip(),
        "Content-Type": "application/json"
    }
    short_name = title[:30] + "..." if len(title) > 30 else title

    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "elements": [
            {
                "type": "voice",
                "text": script,
                "voice": "hi-IN-SwaraNeural"
            },
            {
                "type": "subtitles",
                "settings": {
                    "style": "boxed-word",
                    "font-size": 65,
                    "word-color": "#000000",
                    "box-color": "#FACC15",
                    "line-color": "#FFFFFF",
                    "outline-color": "#000000",
                    "outline-width": 4,
                    "position": "bottom-center"
                }
            }
        ],
        "scenes": [
            {
                "duration": 3,
                "background-color": "#991B1B",
                "transition": {"style": "zoomin", "duration": 0.4},
                "elements": [
                    {
                        "type": "text",
                        "text": "⚠️ PRICE DROP ALERT! ⚠️",
                        "style": "003",
                        "settings": {"font-size": 68, "color": "#FACC15", "text-align": "center"},
                        "y": 190
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 10,
                        "y": 480,
                        "height": 760
                    }
                ]
            },
            {
                "duration": 4,
                "background-color": "#090D16",
                "transition": {"style": "wipeup", "duration": 0.4},
                "elements": [
                    {
                        "type": "text",
                        "text": f"🔥 {short_name}",
                        "style": "001",
                        "settings": {"font-size": 56, "color": "#38BDF8", "text-align": "center"},
                        "y": 190
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": -8,
                        "y": 480,
                        "height": 800
                    }
                ]
            },
            {
                "duration": 3,
                "background-color": "#065F46",
                "elements": [
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 9,
                        "y": 380,
                        "height": 680
                    },
                    {
                        "type": "text",
                        "text": "⚡ ORDER NOW ⚡\n👇 LINK IN DESCRIPTION 👇",
                        "style": "003",
                        "settings": {"font-size": 62, "color": "#FACC15", "text-align": "center"},
                        "y": 1150
                    }
                ]
            }
        ]
    }
    try:
        raw_res = requests.post(JSON2VIDEO_URL, headers=headers, json=payload, timeout=25)
        res = raw_res.json()
        project = res.get("project")
        if not project:
            print("JSON2Video Start Error:", res)
            return None

        print(f"10s High-Voltage Video render ho raha hai (Project ID: {project})...")
        for _ in range(30):
            time.sleep(10)
            status = requests.get(f"{JSON2VIDEO_URL}?project={project}", headers=headers, timeout=25).json()
            movie_status = status.get("movie", {}).get("status")
            if movie_status == "done":
                return status["movie"]["url"]
            elif movie_status == "error":
                print("JSON2Video Render Failed:", status)
                return None
    except Exception as e:
        print("JSON2Video Error:", e)
    return None

def upload_now(video_url, title, link):
    headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY.strip()}"}
    short_title = title[:80] + "..." if len(title) > 80 else title
    caption = f"🚨 PRICE DROP: {short_title} 🔥\n\n🛒 Direct Buy Link: {link}\n\n#shorts #amazonfinds #lootdeals #viralgadgets"

    for p in PROFILES:
        data = {
            "user": p["user"],
            "title": caption,
            "video": video_url,
            "platform[]": p["platforms"]
        }
        try:
            res = requests.post(UPLOAD_URL, headers=headers, data=data, timeout=30)
            print(f"Upload-Post ({p['user']}):", res.status_code, res.text)
        except Exception as e:
            print(f"Upload Error ({p['user']}):", e)
        time.sleep(10)

if __name__ == "__main__":
    print("Step 1: Amazon se product dhoondha ja raha hai...")
    product = get_random_amazon_deal()
    if product:
        print("Product Mila:", product["title"])
        script = make_script(product["title"])
        video = make_video(product["image"], product["title"], script)
        if video:
            print("10s Viral Video Taiyar Hai:", video)
            upload_now(video, product["title"], product["link"])
            print("Kaam Poora Hua!")
        else:
            print("Video nahi ban paya, upload cancel kiya gaya.")

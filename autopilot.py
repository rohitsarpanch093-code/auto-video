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
        "title": "boAt Airdopes 141 TWS Earbuds (42H Playtime)",
        "image": f"{IMG_BASE}51HBom8xz7L{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B09N3ZNHTY?tag={AMAZON_TRACKING_ID}"
    },
    {
        "title": "Fire-Boltt Ninja Call Pro Plus Smart Watch",
        "image": f"{IMG_BASE}61AHiYyu3ZL{D}_SL1500_{D}jpg",
        "link": f"{AMZ_BASE}B0BF57RN3K?tag={AMAZON_TRACKING_ID}"
    },
    {
        "title": "Pigeon Healthifry Digital Air Fryer 4.2L",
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
# 2. HIGH-CONVERTING VIRAL SALES SCRIPT
# ==========================================
def make_script(title):
    url = f"{GEMINI_URL}?key={GEMINI_API_KEY.strip()}"
    prompt = (
        f"Write a high-converting 15-second Hinglish viral Reels/Shorts ad script for: {title}. "
        "Use strong buyer psychology: 1) Shocking pattern-interrupt hook in first 3 seconds, "
        "2) Why everyone is buying it right now, 3) Urgent FOMO call-to-action to click the link in description before price goes up. "
        "Keep it energetic, natural Hinglish, under 40 words. Return ONLY spoken words."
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

    viral_scripts = [
        f"Ruko! Scroll mat karna! Amazon par {title} ki price itni gir gayi hai ki log ise dhada-dhad order kar rahe hain! Yeh secret loot deal kabhi bhi khatam ho sakti hai. Link description mein hai, abhi check karo!",
        f"Bhai, itne kam budget mein isse khatarnak gadget poore market mein nahi milega! {title} par abhi dhamakedar discount chal raha hai. Stock khatam hone se pehle neeche diye link se abhi order karein!",
        f"Agar aap bhi paise bachana chahte hain to yeh video end tak dekhein! {title} abhi Amazon ki top trending deal mein aa gaya hai. Direct kharidne ka link description mein hai, der mat karo!"
    ]
    return random.choice(viral_scripts)

# ==========================================
# 3. 3-SCENE PRO VIRAL VIDEO (JSON2VIDEO)
# ==========================================
def make_video(img_url, title, script):
    headers = {
        "x-api-key": JSON2VIDEO_API_KEY.strip(),
        "Content-Type": "application/json"
    }
    short_name = title[:38] + "..." if len(title) > 38 else title

    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "elements": [
            {
                "type": "voice",
                "text": script,
                "voice": "hi-IN-MadhurNeural"
            },
            {
                "type": "subtitles",
                "settings": {
                    "style": "classic",
                    "font-size": 55,
                    "word-color": "#FACC15",
                    "line-color": "#FFFFFF",
                    "outline-color": "#000000",
                    "outline-width": 4,
                    "position": "bottom-center"
                }
            }
        ],
        "scenes": [
            {
                "duration": 4,
                "background-color": "#7F1D1D",
                "transition": {"style": "wipeleft", "duration": 0.5},
                "elements": [
                    {
                        "type": "text",
                        "text": "🚨 AMAZON SECRET LOOT! 🚨",
                        "style": "003",
                        "settings": {"font-size": 65, "color": "#FACC15", "text-align": "center"},
                        "y": 220
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 8,
                        "y": 550,
                        "height": 750
                    }
                ]
            },
            {
                "duration": 7,
                "background-color": "#0F172A",
                "transition": {"style": "fade", "duration": 0.5},
                "elements": [
                    {
                        "type": "text",
                        "text": f"🔥 {short_name}",
                        "style": "001",
                        "settings": {"font-size": 52, "color": "#38BDF8", "text-align": "center"},
                        "y": 200
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": -5,
                        "y": 520,
                        "height": 800
                    }
                ]
            },
            {
                "duration": 4,
                "background-color": "#064E3B",
                "elements": [
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 6,
                        "y": 420,
                        "height": 680
                    },
                    {
                        "type": "text",
                        "text": "⚡ LIMITED TIME OFFER ⚡\n👇 LINK IN DESCRIPTION 👇",
                        "style": "003",
                        "settings": {"font-size": 60, "color": "#FACC15", "text-align": "center"},
                        "y": 1220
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

        print(f"Pro Viral Video render ho raha hai (Project ID: {project})...")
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
    caption = f"🚨 LOOT DEAL: {short_title} 🔥\n\n🛒 Direct Buy Link: {link}\n\n#shorts #amazonfinds #lootdeals #viralgadgets"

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
            print("Viral Video Taiyar Hai:", video)
            upload_now(video, product["title"], product["link"])
            print("Kaam Poora Hua!")
        else:
            print("Video nahi ban paya, upload cancel kiya gaya.")

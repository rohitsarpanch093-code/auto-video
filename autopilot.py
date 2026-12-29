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

# URLs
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
    queries = ["smartwatch", "earbuds", "home gadgets", "kitchen tools", "gaming accessories", "mens shoes"]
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
                photo = item.get("product_photo", "")
                if photo:
                    return {
                        "title": item.get("product_title", "Amazon Best Seller"),
                        "image": photo,
                        "link": f"{raw_url}?tag={AMAZON_TRACKING_ID.strip()}"
                    }
    except Exception as e:
        print("Amazon API Warning, using backup:", e)
    return random.choice(BACKUP_PRODUCTS)

# ==========================================
# 2. KHATARNAK VIRAL MASTER PROMPT (GEMINI)
# ==========================================
def make_script(title):
    url = f"{GEMINI_URL}?key={GEMINI_API_KEY.strip()}"
    short_prod = title[:45]
    prompt = (
        f"Act as a viral Indian YouTube Shorts & Instagram Reels creator. "
        f"Write a 9-second high-voltage, aggressive, fast-paced Hinglish ad script for: '{short_prod}'. "
        "Rules:\n"
        "1. Strictly under 22 words so it speaks fast in 9 seconds.\n"
        "2. 0-2 sec Hook: Start with a shocking line like 'Ruko! Yeh galti mat karna...' or 'Itna sasta kaise ho gaya?!'\n"
        "3. 2-6 sec Body: Highlight why everyone is buying this right now.\n"
        "4. 6-9 sec CTA: Urgent FOMO - 'Link description mein hai, stock khatam hone se pehle abhi loot lo!'\n"
        "5. Return ONLY the spoken Hinglish lines. No emojis, no quotes, no extra text."
    )
    try:
        res = requests.post(
            url,
            json={"contents": [{"parts": [{"text": prompt}]}]},
            timeout=20
        )
        data = res.json()
        if "candidates" in data:
            script_text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            return script_text.replace('"', '').replace('*', '')
    except Exception as e:
        print("Gemini Warning, using fallback script:", e)

    punchy_scripts = [
        f"Ruko! Amazon par {short_prod} ka price achanak gir gaya hai! Yeh loot deal sirf aaj ke liye hai, link description mein hai abhi loot lo!",
        f"Bhai, itne saste mein {short_prod} dobara nahi milega! Stock khatam hone se pehle description ke link par click karke abhi order karo!",
        f"Alert! {short_prod} par ab tak ka sabse bada discount chal raha hai! Price badhne se pehle link description mein hai, jaldi check karo!"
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
    short_name = title[:28] + "..." if len(title) > 28 else title

    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "elements": [
            {
                "type": "voice",
                "text": script,
                "voice": "hi-IN-MadhurNeural",
                "rate": "+12%"
            },
            {
                "type": "subtitles",
                "settings": {
                    "style": "boxed-word",
                    "font-size": 72,
                    "word-color": "#000000",
                    "box-color": "#FACC15",
                    "line-color": "#FFFFFF",
                    "outline-color": "#000000",
                    "outline-width": 5,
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
                    {
                        "type": "text",
                        "text": "🚨 BIGGEST LOOT DEAL 🚨",
                        "style": "003",
                        "settings": {"font-size": 65, "color": "#FACC15", "text-align": "center"},
                        "y": 180
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 15,
                        "y": 460,
                        "height": 780
                    }
                ]
            },
            {
                "duration": 4,
                "background-color": "#0F172A",
                "transition": {"style": "wipeup", "duration": 0.3},
                "elements": [
                    {
                        "type": "text",
                        "text": f"🔥 {short_name}",
                        "style": "001",
                        "settings": {"font-size": 55, "color": "#38BDF8", "text-align": "center"},
                        "y": 180
                    },
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": -12,
                        "y": 460,
                        "height": 820
                    },
                    {
                        "type": "text",
                        "text": "⚡ LIMITED STOCK ⚡",
                        "style": "003",
                        "settings": {"font-size": 58, "color": "#F43F5E", "text-align": "center"},
                        "y": 1400
                    }
                ]
            },
            {
                "duration": 3,
                "background-color": "#064E3B",
                "elements": [
                    {
                        "type": "image",
                        "src": img_url,
                        "zoom": 14,
                        "y": 360,
                        "height": 700
                    },
                    {
                        "type": "text",
                        "text": "👇 BUY LINK IN DESCRIPTION 👇\n🛒 ORDER FAST!",
                        "style": "003",
                        "settings": {"font-size": 60, "color": "#FACC15", "text-align": "center"},
                        "y": 1180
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

        print(f"10s Khatarnak Video render ho raha hai (Project ID: {project})...")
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

# ==========================================
# 4. 100% SAFE UPLOAD (UNDER 100 CHARS TITLE)
# ==========================================
def upload_now(video_url, title, link):
    headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY.strip()}"}
    
    # YouTube Title strictly under 95 characters
    clean_prod = title.replace("\n", " ").strip()
    if len(clean_prod) > 55:
        clean_prod = clean_prod[:52] + "..."
        
    safe_yt_title = f"🚨 LOOT DEAL: {clean_prod} 🔥 #shorts"
    safe_yt_title = safe_yt_title[:95]  # Double safety check for 100 char limit

    full_description = (
        f"🚨 PRICE DROP ALERT: {title} 🔥\n\n"
        f"🛒 Direct Amazon Buy Link:\n{link}\n\n"
        f"⚡ Hurry! Offer valid for limited time only.\n"
        f"#shorts #amazonfinds #lootdeals #viralgadgets #techdeals #india"
    )

    for p in PROFILES:
        data = {
            "user": p["user"],
            "title": safe_yt_title,
            "description": full_description,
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
        print("Generated Script:", script)
        video = make_video(product["image"], product["title"], script)
        if video:
            print("10s Viral Video Taiyar Hai:", video)
            upload_now(video, product["title"], product["link"])
            print("Kaam Poora Hua!")
        else:
            print("Video nahi ban paya, upload cancel kiya gaya.")

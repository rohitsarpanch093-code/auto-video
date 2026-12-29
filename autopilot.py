import requests
import time
import random

AMAZON_TRACKING_ID = "rohit061b-21"
RAPIDAPI_KEY = "81389be269msh313e3adec2ceba8p11a7bdjsn1d4506650f6f"
GEMINI_API_KEY = "AQ.Ab8RN6Juu3Q2UqHRcSREqgMQTNIQSHy89pefi8N2IM3D84Am_g"
JSON2VIDEO_API_KEY = "4aheLQsf8U3elaK3kV7dQriSGHSeRGGD4Dk4n2Uh"
UPLOAD_POST_API_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InJvaGl0c2FycGFuY2gwOTNAZ21haWwuY29tIiwiZXhwIjo0OTUxOTczMTYxLCJqdGkiOiI1ZTBmNmMyNi01NjBiLTQ5MDgtYmYwOC1iNGFiYzY3YWM4ZDQifQ.i3AtItm-fnGkVEJITIJeBfeyuJ7uRoBLPJr5B52-5hM"

PROFILES = [
    {"user": "default", "platforms": ["youtube", "facebook", "instagram"]},
    {"user": "Rohit", "platforms": ["youtube", "facebook", "instagram"]},
]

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

def get_deal():
    headers = {"x-rapidapi-key": RAPIDAPI_KEY, "x-rapidapi-host": RAPID_HOST}
    queries = ["smartwatch", "earbuds", "home gadgets", "kitchen tools"]
    try:
        res = requests.get(RAPID_URL, headers=headers, params={"query": random.choice(queries), "country": "IN"}, timeout=20)
        if res.status_code == 200 and res.text.strip():
            products = res.json().get("data", {}).get("products", [])
            if products:
                item = random.choice(products[:15])
                raw_url = item.get("product_url", "").split("?")[0]
                if item.get("product_photo"):
                    return {
                        "title": item.get("product_title", "Amazon Best Deal"),
                        "image": item.get("product_photo"),
                        "link": f"{raw_url}?tag={AMAZON_TRACKING_ID}"
                    }
    except Exception:
        pass
    return random.choice(BACKUP_PRODUCTS)

def make_script(title):
    short_prod = title[:40]
    url = f"{GEMINI_URL}?key={GEMINI_API_KEY}"
    prompt = f"Write a 9-second high-energy Hinglish Reels ad script for {short_prod}. Under 20 words. Shocking hook + urgency to click description link. Only spoken text."
    try:
        res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=15).json()
        if "candidates" in res:
            return res["candidates"][0]["content"]["parts"][0]["text"].strip().replace('"', '')
    except Exception:
        pass
    return f"Ruko! Amazon par {short_prod} ka price achanak gir gaya hai! Stock khatam hone se pehle description ke link se abhi order karo!"

def make_video(img_url, title, script):
    headers = {"x-api-key": JSON2VIDEO_API_KEY, "Content-Type": "application/json"}
    short_name = title[:26] + "..." if len(title) > 26 else title
    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "elements": [
            {"type": "voice", "text": script, "voice": "hi-IN-SwaraNeural", "rate": "+15%"},
            {
                "type": "subtitles",
                "settings": {
                    "style": "boxed-word",
                    "font-size": 70,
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
                    {"type": "text", "text": "BIGGEST LOOT DEAL", "style": "003", "settings": {"font-size": 65, "color": "#FACC15", "text-align": "center"}, "y": 180},
                    {"type": "image", "src": img_url, "zoom": 8, "y": 460, "height": 780}
                ]
            },
            {
                "duration": 4,
                "background-color": "#0F172A",
                "transition": {"style": "wipeup", "duration": 0.3},
                "elements": [
                    {"type": "text", "text": short_name, "style": "001", "settings": {"font-size": 55, "color": "#38BDF8", "text-align": "center"}, "y": 180},
                    {"type": "image", "src": img_url, "zoom": -8, "y": 460, "height": 820},
                    {"type": "text", "text": "LIMITED STOCK OFFER", "style": "003", "settings": {"font-size": 55, "color": "#F43F5E", "text-align": "center"}, "y": 1400}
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
        print("Video render ho raha hai:", project)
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

def upload_now(video_url, title, link):
    headers = {"Authorization": f"Apikey {UPLOAD_POST_API_KEY}"}
    clean_prod = title[:50].replace("\n", " ").strip()
    yt_title = f"LOOT DEAL: {clean_prod} #shorts"[:95]
    desc = f"PRICE DROP: {title}\n\nBuy Link: {link}\n\n#shorts #amazonfinds #deals"

    for p in PROFILES:
        data = {"user": p["user"], "title": yt_title, "description": desc, "video": video_url, "platform[]": p["platforms"]}
        try:
            res = requests.post(UPLOAD_URL, headers=headers, data=data, timeout=30)
            print(f"Upload ({p['user']}):", res.status_code, res.text)
        except Exception as e:
            print(f"Upload Error ({p['user']}):", e)
        time.sleep(10)

if __name__ == "__main__":
    product = get_deal()
    if product:
        print("Product:", product["title"])
        script = make_script(product["title"])
        video = make_video(product["image"], product["title"], script)
        if video:
            print("Video Ready:", video)
            upload_now(video, product["title"], product["link"])
            print("Done!")

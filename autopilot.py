
import os
import time
import random
import requests

# ==========================================
# 1. CONFIGURATION - GITHUB SECRETS
# ==========================================

AMAZON_TRACKING_ID = os.getenv("rohit061b-21", "")
RAPIDAPI_KEY = os.getenv("81389be269msh313e3adec2ceba8p11a7bdjsn1d4506650f6f", "")
GEMINI_API_KEY = os.getenv("AQ.Ab8RN6Juu3Q2UqHRcSREqgMQTNIQSHy89pefi8N2IM3D84Am_g", "")
JSON2VIDEO_API_KEY = os.getenv("4aheLQsf8U3elaK3kV7dQriSGHSeRGGD4Dk4n2Uh", "")
UPLOAD_POST_API_KEY = os.getenv("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InJvaGl0c2FycGFuY2gwOTNAZ21haWwuY29tIiwiZXhwIjo0OTUxOTczMTYxLCJqdGkiOiI1ZTBmNmMyNi01NjBiLTQ5MDgtYmYwOC1iNGFiYzY3YWM4ZDQifQ.i3AtItm-fnGkVEJITIJeBfeyuJ7uRoBLPJr5B52-5hM", "")

# Screenshot ke log mein available profile: Rohit
UPLOAD_PROFILE = os.getenv("UPLOAD_POST_PROFILE", "Rohit")

# Sirf wahi platforms rakho jo Rohit profile mein connected hain.
PLATFORMS = [
    "youtube",
    "facebook",
    "instagram"
]

# API URLs
RAPID_HOST = "real-time-amazon-data.p.rapidapi.com"
RAPID_URL = f"https://{RAPID_HOST}/search"

GEMINI_URL = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-2.5-flash:generateContent"
)

JSON2VIDEO_URL = "https://api.json2video.com/v2/movies"
UPLOAD_URL = "https://api.upload-post.com/api/upload"

SESSION = requests.Session()

# ==========================================
# 2. BACKUP PRODUCTS
# ==========================================

BACKUP_PRODUCTS = [
    {
        "title": "boAt Airdopes 141 Bluetooth Earbuds",
        "image": "https://m.media-amazon.com/images/I/51HBom8xz7L._SL1500_.jpg",
        "link": "https://www.amazon.in/dp/B09N3ZNHTY"
    },
    {
        "title": "Fire-Boltt Ninja Call Pro Plus Smart Watch",
        "image": "https://m.media-amazon.com/images/I/61AHiYyu3ZL._SL1500_.jpg",
        "link": "https://www.amazon.in/dp/B0BF57RN3K"
    },
    {
        "title": "Pigeon Healthifry Digital Air Fryer",
        "image": "https://m.media-amazon.com/images/I/71+8uTMDRFL._SL1500_.jpg",
        "link": "https://www.amazon.in/dp/B09G6D7731"
    },
    {
        "title": "OnePlus Bullets Z2 Neckband",
        "image": "https://m.media-amazon.com/images/I/51UhwaQXCpL._SL1500_.jpg",
        "link": "https://www.amazon.in/dp/B09TVVGXWS"
    }
]

# ==========================================
# 3. CHECK CONFIGURATION
# ==========================================

def check_configuration():
    required = {
        "RAPIDAPI_KEY": RAPIDAPI_KEY,
        "GEMINI_API_KEY": GEMINI_API_KEY,
        "JSON2VIDEO_API_KEY": JSON2VIDEO_API_KEY,
        "UPLOAD_POST_API_KEY": UPLOAD_POST_API_KEY,
        "AMAZON_TRACKING_ID": AMAZON_TRACKING_ID
    }

    missing = [name for name, value in required.items() if not value]

    if missing:
        print("Missing GitHub Secrets:", ", ".join(missing))
        return False

    if not UPLOAD_PROFILE:
        print("Upload-Post profile missing!")
        return False

    print("Configuration check successful.")
    print("Upload Profile:", UPLOAD_PROFILE)
    print("Platforms:", PLATFORMS)

    return True

# ==========================================
# 4. AMAZON PRODUCT SEARCH
# ==========================================

def get_random_amazon_deal():

    headers = {
        "x-rapidapi-key": RAPIDAPI_KEY,
        "x-rapidapi-host": RAPID_HOST
    }

    queries = [
        "smartwatch",
        "earbuds",
        "home gadgets",
        "kitchen tools",
        "mens shoes"
    ]

    try:
        response = SESSION.get(
            RAPID_URL,
            headers=headers,
            params={
                "query": random.choice(queries),
                "country": "IN"
            },
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        products = data.get("data", {}).get("products", [])

        valid_products = [
            item for item in products
            if item.get("product_title")
            and item.get("product_photo")
            and item.get("product_url")
        ]

        if valid_products:
            item = random.choice(valid_products[:15])

            raw_url = item["product_url"].split("?")[0]

            return {
                "title": item["product_title"],
                "image": item["product_photo"],
                "link": (
                    f"{raw_url}?tag={AMAZON_TRACKING_ID}"
                )
            }

    except Exception as error:
        print("Amazon API Error:", error)

    print("Backup product selected.")

    product = random.choice(BACKUP_PRODUCTS).copy()

    product["link"] += f"?tag={AMAZON_TRACKING_ID}"

    return product

# ==========================================
# 5. GEMINI SCRIPT GENERATION
# ==========================================

def make_script(title):

    prompt = (
        f"Write a catchy 15-second Hinglish promotional "
        f"script for {title}. "
        "Use a strong opening hook, natural Hindi speech, "
        "and a short call to action. "
        "Under 40 words. "
        "Do not invent discounts, prices or product claims. "
        "Return only spoken text."
    )

    try:
        response = SESSION.post(
            GEMINI_URL,
            params={"key": GEMINI_API_KEY},
            json={
                "contents": [{
                    "parts": [{"text": prompt}]
                }]
            },
            timeout=40
        )

        response.raise_for_status()
        data = response.json()

        candidates = data.get("candidates", [])

        if candidates:
            parts = candidates[0].get("content", {}).get("parts", [])

            if parts and parts[0].get("text"):
                return parts[0]["text"].strip()

        print("Gemini returned no script:", data)

    except Exception as error:
        print("Gemini API Error:", error)

    return (
        f"Doston, dekhiye {title}! "
        "Iske features aur details jaanne ke liye "
        "description mein diye gaye link ko check karein."
    )

# ==========================================
# 6. VIDEO GENERATION
# ==========================================

def make_video(img_url, script):

    headers = {
        "x-api-key": JSON2VIDEO_API_KEY,
        "Content-Type": "application/json"
    }

    payload = {
        "resolution": "instagram-story",
        "quality": "high",
        "scenes": [{
            "background-color": "#111827",
            "elements": [
                {
                    "type": "image",
                    "src": img_url,
                    "duration": 15,
                    "zoom": 5
                },
                {
                    "type": "voice",
                    "text": script,
                    "voice": "hi-IN-MadhurNeural"
                }
            ]
        }]
    }

    try:
        response = SESSION.post(
            JSON2VIDEO_URL,
            headers=headers,
            json=payload,
            timeout=40
        )

        response.raise_for_status()
        result = response.json()

        project = result.get("project")

        if not project:
            print("Video creation error:", result)
            return None

        print("Video project created:", project)

        for attempt in range(36):

            time.sleep(10)

            status_response = SESSION.get(
                JSON2VIDEO_URL,
                headers=headers,
                params={"project": project},
                timeout=30
            )

            status_response.raise_for_status()
            status_data = status_response.json()

            movie = status_data.get("movie", {})
            movie_status = movie.get("status")

            print(
                f"Render Check {attempt + 1}/36:",
                movie_status
            )

            if movie_status == "done":
                video_url = movie.get("url")

                if video_url:
                    print("Video Ready:", video_url)
                    return video_url

                print("Video URL missing.")
                return None

            if movie_status == "error":
                print("Render failed:", status_data)
                return None

        print("Video rendering timed out.")

    except Exception as error:
        print("JSON2Video Error:", error)

    return None

# ==========================================
# 7. AUTOMATIC SOCIAL MEDIA UPLOAD
# ==========================================

def upload_now(video_url, title, link):

    headers = {
        "Authorization": f"Apikey {UPLOAD_POST_API_KEY}"
    }

    caption = (
        f"{title[:85]}\n\n"
        f"Product Link: {link}\n\n"
        "#shorts #amazonfinds #deals"
    )

    data = {
        "user": UPLOAD_PROFILE,
        "title": caption,
        "video": video_url,
        "platform[]": PLATFORMS
    }

    try:
        print("Sending video to Upload-Post...")
        print("Profile:", UPLOAD_PROFILE)
        print("Platforms:", PLATFORMS)

        response = SESSION.post(
            UPLOAD_URL,
            headers=headers,
            data=data,
            timeout=120
        )

        print("Upload HTTP Status:", response.status_code)
        print("Upload Response:", response.text)

        try:
            result = response.json()
        except ValueError:
            print("Upload API returned invalid JSON.")
            return False

        if response.ok and result.get("success") is True:
            print("Upload request accepted successfully.")

            if result.get("request_id"):
                print("Upload Request ID:", result["request_id"])

            if result.get("results"):
                for platform, details in result["results"].items():
                    print(platform, ":", details)

            return True

        print("Upload failed:", result)
        return False

    except requests.exceptions.Timeout:
        print(
            "Upload timed out. Check Upload-Post status "
            "before retrying to avoid duplicate posts."
        )
    except Exception as error:
        print("Upload Error:", error)

    return False

# ==========================================
# 8. MAIN AUTOMATION
# ==========================================

def main():

    print("================================")
    print("AUTOMATIC PRODUCT VIDEO BOT")
    print("================================")

    if not check_configuration():
        return

    print("\nStep 1: Finding Amazon product...")

    product = get_random_amazon_deal()

    if not product:
        print("Product not found.")
        return

    print("Product:", product["title"])

    if not product["image"] or not product["link"]:
        print("Product image or link missing.")
        return

    print("\nStep 2: Generating Hinglish script...")

    script = make_script(product["title"])

    print("Script:", script)

    print("\nStep 3: Creating video...")

    video = make_video(product["image"], script)

    if not video:
        print("Video creation failed. Upload cancelled.")
        return

    print("\nVideo successfully created.")

    print("\nStep 4: Uploading to social media...")

    uploaded = upload_now(
        video,
        product["title"],
        product["link"]
    )

    if uploaded:
        print("\nUpload request completed.")
    else:
        print("\nUpload needs attention.")

    print("\nAUTOMATION FINISHED.")

if __name__ == "__main__":
    main()

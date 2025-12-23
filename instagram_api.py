# instagram_api.py

import requests
from config import ACCESS_TOKEN, IG_USER_ID

# 🔁 Switch between MOCK and REAL mode
USE_MOCK = True   # ← برای GitHub همیشه True باشد

def get_insights():
    if USE_MOCK:
        return get_mock_insights()
    else:
        return get_real_insights()


# ---------------- MOCK DATA ----------------
def get_mock_insights():
    return {
        "data": [
            {
                "id": "reel_001",
                "type": "reel",
                "likes": 120,
                "comments": 35,
                "saved": 48,
                "watch_time": 72,
                "reach": 1200
            },
            {
                "id": "post_002",
                "type": "post",
                "likes": 60,
                "comments": 10,
                "saved": 15,
                "watch_time": 0,
                "reach": 700
            }
        ]
    }


# ---------------- REAL META API ----------------
def get_real_insights():
    url = f"https://graph.facebook.com/v18.0/{IG_USER_ID}/media"
    params = {
        "fields": "id,media_type,like_count,comments_count,"
                  "insights.metric(reach,impressions,saved)",
        "access_token": ACCESS_TOKEN
    }
    response = requests.get(url, params=params)
    return response.json()

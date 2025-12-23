# Instagram Growth Intelligence Dashboard – User Guide

This guide explains how to use the **Instagram Growth Intelligence Dashboard**.

---

## 1️⃣ Overview

This application is a **growth-focused Instagram analytics tool** that helps you:

- Identify high-potential posts and reels  
- Analyze account growth trends  
- Receive smart alerts for engagement, reels, and stories  
- Visualize content performance with charts  
- Integrate ML for future growth prediction

> Note: By default, the application runs in **Mock Mode**, which requires no real Instagram or Telegram API keys.

---

## 2️⃣ Prerequisites

### Install required Python packages:

```bash
pip install -r requirements.txt
````

**Main packages:**

* Python ≥ 3.8
* Tkinter (GUI)
* pandas
* matplotlib
* scikit-learn
* python-telegram-bot (for real Telegram alerts)

---

## 3️⃣ Running the Application

### Mock Mode (Recommended for GitHub / Portfolio)

```bash
python main.py
```

* Uses **Mock Data** to simulate Instagram content
* Shows growth charts and high-potential posts
* Telegram alerts are **printed to the console**

> Mock Mode is ideal for portfolio demos, recruiter reviews, and safe GitHub sharing.

---

### Real Mode (Optional)

1. In `instagram_api.py`, set:

```python
USE_MOCK = False
```

2. In `config.py`, add your real credentials:

```python
ACCESS_TOKEN = "YOUR_META_ACCESS_TOKEN"
IG_USER_ID = "YOUR_INSTAGRAM_BUSINESS_ID"
TELEGRAM_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
TELEGRAM_CHAT_ID = "YOUR_CHAT_ID"
```

3. Run the application:

```bash
python main.py
```

* Retrieves real data from Instagram
* Calculates Interest Scores and growth analysis
* Displays charts and high-potential content
* Sends smart alerts to your Telegram bot

> Make sure your Instagram account is **Business or Creator** and your access token is valid.

---

## 4️⃣ User Interface (GUI)

* **Run Growth Analysis:** Starts content analysis
* **High-Potential Content List:** Displays posts/reels with high Interest Scores
* **Chart:** Visualizes Interest Score trends

> In Mock Mode, data is simulated, but the UI is fully functional.

---

## 5️⃣ Security & Recommendations

* **Do not commit real API keys to GitHub**
* Use **Mock Mode** for portfolio and demo purposes
* Store real tokens in a **local config file** or `.env`
* Real Mode should only be run in a secure local environment

---

## 6️⃣ Project Structure

```
instagram_growth_portfolio/
│
├── main.py              # Application entry point
├── gui.py               # Tkinter GUI
├── instagram_api.py     # Mock / Real data source
├── analyzer.py          # Growth & interest analysis
├── dashboard.py         # Charts and visual insights
├── ml_predictor.py      # ML-based growth prediction
├── telegram_alert.py    # Alert system
├── config.py            # Real API credentials (optional)
├── README.md
└── HOW_TO_USE.md        # This file
```

---

## 7️⃣ Future Improvements

* Predict viral content type and optimal posting time with ML
* Advanced smart alerts based on growth trends and audience interest
* Professional dashboard similar to Meta Business Suite
* Excel export and Heatmap for in-depth content analysis

---

## 8️⃣ Support & Contact

* Developer: **[ZahraAzadeh]**
* Email: **[zahra.azadeh.1362@gmail.com]**
* GitHub: **[https://github.com/ZahraAzadeh]**

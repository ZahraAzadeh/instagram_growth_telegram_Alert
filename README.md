# 📈 Instagram Growth Intelligence Dashboard

A **portfolio-ready Python application** designed to analyze Instagram content performance
using a **growth-driven and audience-interest–based approach**.

Unlike traditional analytics tools that focus on performance drops,  
this project is built to **detect growth opportunities** and identify
**high-potential posts and reels** based on real engagement signals.

---

## 🎯 Problem Statement

Most Instagram analytics solutions answer the question:

> “What went wrong?”

This project answers a different and more valuable question:

> **“What is working well right now, and how can we grow faster?”**

---

## 💡 Solution Overview

The system analyzes Instagram content using **audience interest signals** such as:
- Saves
- Shares
- Comments
- Likes
- Watch Time (Reels)

These signals are combined into a custom **Interest Score**, which is used to:
- Detect content with strong growth potential
- Recommend actionable growth steps
- Trigger smart alerts

---

## 🚀 Key Features

### 1️⃣ Growth-Based Content Analysis
- Custom **Interest Score**
- Identifies high-potential posts & reels
- Compares content performance relative to recent averages

### 2️⃣ Smart Action Alerts
- Detects the best moment to:
  - Engage with followers (reply, like, comment)
  - Publish a new reel
  - Add a CTA story
- Telegram alert system (optional / extendable)

### 3️⃣ Professional Analytics Dashboard
- Visualizes Interest Score trends
- Compares content performance
- Designed for decision-making, not raw numbers

### 4️⃣ Machine Learning (ML-Ready Architecture)
- Predicts short-term growth trends
- Easily extendable to:
  - Viral content classification
  - Best posting time prediction
  - Topic performance analysis

---

## 🧪 Mock Mode (Default)

This project runs **entirely in Mock Mode by default**.

### Why Mock Mode?
- Safe for GitHub and portfolio sharing
- No Instagram account or API keys required
- Fully runnable and demo-ready
- Allows reviewers to test the system instantly

> Real Instagram Graph API integration is included in the architecture  
> but intentionally disabled by default for security and portability.

---

## 🛠 Tech Stack

- **Python**
- **Tkinter** (Desktop GUI)
- **Pandas** (Data analysis)
- **Matplotlib** (Visualization)
- **Scikit-learn** (Machine Learning)
- **Telegram Bot API** (Alerts)

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python main.py

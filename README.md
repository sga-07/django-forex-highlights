# 💱 Django Forex Highlights

## 📌 Overview
A Django web app that allows users to **sign up / log in** and view a **Highlights page** with live forex exchange rates.  
The app fetches real-time and historical forex data from a free third-party API (CurrencyLayer) and displays it to logged-in users.

> ⚠️ Free-tier API usage means requests are **rate-limited** — data may be limited or delayed.

---

## ✨ Features
- 🔑 **User Authentication** (signup, login, logout) with `django-allauth`
- 📊 **Highlights Page** — fetches live forex prices via API call
- 🕑 **Historical Data** — demo of historical forex rates
- 💵 **Currency Exchange (Demo)** — basic calculator to convert amounts
- 📂 **Transaction History** — mock transaction records stored per user
- ⚙️ **Environment-based config** — API keys & secrets in `.env`

---

## 🛠️ Tech Stack
- **Backend:** Django 4.x
- **Frontend:** Django Templates (Bootstrap-friendly)
- **Auth:** django-allauth
- **API Calls:** requests
- **HTML Parsing:** BeautifulSoup (for currency list)
- **Environment Management:** django-environ

---

## ⚙️ Setup Instructions

### 1. Clone repo
```bash
git clone https://github.com/<your-username>/django-forex-highlights.git
cd django-forex-highlights
```

### 2. Create virtual environment
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment
Copy `.env.example` to `.env`:
```
DEBUG=True
SECRET_KEY=change-me
ALLOWED_HOSTS=127.0.0.1,localhost

FOREX_API_BASE=https://api.currencylayer.com
FOREX_API_KEY=your_api_key_here
FOREX_HIST_DATE=2020-07-07
FOREX_CACHE_TTL=60
```

⚠️ Replace `your_api_key_here` with a valid key from [CurrencyLayer](https://currencylayer.com/) (or another forex API).

### 5. Run migrations & create superuser
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Start server
```bash
python manage.py runserver
```

App will run at: http://127.0.0.1:8000/

---

## 📸 Pages Overview
- `/accounts/signup/` → User registration  
- `/accounts/login/` → User login  
- `/highlights/` → Live forex highlights page  
- `/exchange/` → Convert between currencies  
- `/transaction_history/` → View your demo transactions  

---

## 🚧 Limitations
- Free API tier limits requests (may restrict available symbols or refresh rate).  
- Payment flow (Stripe checkout) was planned but **not completed**.  
- Demo-only: transactions and conversions are stored in DB but **not linked to real money**.  

---

## 🔮 Future Enhancements
- Integrate Stripe payment for coin purchase demo.  
- Add charting for currency price trends.  
- Schedule automatic API fetches (Celery + Redis).  
- Support multiple free/paid forex APIs for redundancy.  

---

## 📄 License
This project is released under the **MIT License**.

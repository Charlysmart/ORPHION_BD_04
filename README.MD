# 🔗 FastAPI Link Shortener API

A simple and production-style URL Shortener built with **FastAPI** that converts long URLs into short, shareable links and automatically redirects users to the original destination.

The project also includes **click analytics, persistent database storage, async support, and a clean modular structure**.

---

## 🚀 Features

✅ Shorten long URLs  
✅ Automatic redirection using short codes  
✅ Click tracking (analytics)  
✅ Persistent storage using database  
✅ Async FastAPI backend  
✅ Clean modular project structure  
✅ Random short code generator (utils folder)

---

## 🛠 Tech Stack

- FastAPI
- SQLAlchemy (AsyncSession)
- SQLite (can be switched to PostgreSQL)
- Uvicorn
- Python 3.10+

---

## 📁 Project Structure

├── main.py # app entry point
├── database/ # DB connection/session
├── model/ # SQLAlchemy models
├── router/ # API routes
├── service/ # database operations
├── utils/ # short code generator

---


---

## ⚙️ Installation

### 1️⃣ Clone project

```bash
git clone https://github.com/Charlysmart/ORPHION_BD_04.git
cd link-shortener
```

### 2️⃣ Install from it

```bash
pip install -r requirements.txt
```

### 3️⃣ Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 4️⃣ Install dependencies
```bash
pip install fastapi uvicorn sqlalchemy
```

## ▶️ Run Server
```bash
uvicorn main:app --reload
```


### Open:

```bash
http://127.0.0.1:8000/docs
```


Swagger UI will appear.

## 📌 API Endpoints
### 🔹 Shorten URL
POST
```bash
http://127.0.0.1:8000/shorten_url
```

Request
{
  "url": "https://google.com"
}

Response
{
  "short_url": "http://127.0.0.1:8000/abc123"
}

### 🔹 Analytics

Returns click statistics for a short link.

GET
```bash
http://127.0.0.1:8000/analytics?code=abc123
```

Response
{
  "url": "https://google.com",
  "id": 1,
  "code": "abc123",
  "clicks": 5,
  "time_created": "...",
  "count": 4
}

### 🔹 Redirection

Automatically redirects to original URL.

GET
```bash
http://127.0.0.1:8000/{code}
```


Example:

http://127.0.0.1:8000/abc123


➡ Redirects to the stored long URL

## 📸 API Preview

![Redoc Ui]("image/redoc.png)

## 🧠 How It Works

User submits a long URL

Backend generates a unique short code (utils generator)

Code + URL saved in database

Visiting the short code triggers redirect

Click count increases for analytics
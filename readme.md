# 🚀 Flask REST API with Docker & MySQL

## 📌 Project Overview

This project is a **Flask-based REST API** with:

* JWT Authentication (Access + Refresh Tokens)
* Role-Based Access Control
* MySQL Database
* Docker & Docker Compose setup
* Rate Limiting (Flask-Limiter)
* API Documentation (Swagger)

---

## 🛠️ Tech Stack

* Python (Flask)
* MySQL
* Docker & Docker Compose
* SQLAlchemy ORM
* JWT Authentication

---

## 📁 Project Structure

```
rest_api_flask/
│── app.py
│── Dockerfile
│── docker-compose.yml
│── README.md
```

---

## ⚙️ Prerequisites

Make sure you have installed:

* Docker
* Docker Compose

Check versions:

```bash
docker --version
docker-compose --version
```

---

## 🚀 How to Run the Project

### 🔹 Step 1: Clone Repository

```bash
git clone <your-repo-url>
cd rest_api_flask
```

---

### 🔹 Step 2: Stop Previous Containers (if any)

```bash
docker-compose down -v
```

---

### 🔹 Step 3: Build and Start Services

```bash
docker-compose up --build
```

---

### 🔹 Step 4: Wait for Services

Wait until you see:

```
Database connected!
Running on http://0.0.0.0:5000
```

---

### 🔹 Step 5: Access API

Open in browser:

```
http://127.0.0.1:5001/
```

Expected response:

```json
{
  "message": "REST API is running"
}
```

---

## 🧪 API Testing (Postman)

---

### 🔐 1. Login

**POST** `/login`

```
http://127.0.0.1:5001/login
```

Body:

```json
{
  "email": "admin@gmail.com",
  "password": "admin123"
}
```

Response:

```json
{
  "access_token": "...",
  "refresh_token": "..."
}
```

---

### 👤 2. Create User

**POST** `/users`

Headers:

```
Authorization: Bearer <access_token>
Content-Type: application/json
```

Body:

```json
{
  "name": "Guru"
}
```

---

### 📄 3. Get Users

**GET** `/users`

Headers:

```
Authorization: Bearer <access_token>
```

---

### 🔁 4. Refresh Token

**POST** `/refresh`

Body:

```json
{
  "refresh_token": "<your_refresh_token>"
}
```

---

## 🐳 Docker Details

### Services:

* **web** → Flask API
* **db** → MySQL database

### Ports:

* Flask → `5001`
* MySQL → `3307`

---

## ⚠️ Common Issues & Fixes

---

### ❌ Port already in use

```bash
lsof -i :5000
kill -9 <PID>
```

---

### ❌ Database connection error

* Wait a few seconds (DB startup delay)
* Retry (auto-handled in app)

---

### ❌ cryptography error

Ensure Dockerfile includes:

```dockerfile
pip install cryptography
```

---

## 🧠 Features

* JWT Authentication
* Refresh Tokens
* Role-based authorization
* Dockerized setup
* MySQL integration
* Rate limiting for APIs

---

## 📌 Notes

* Do NOT run `python app.py` directly
* Always use Docker (`docker-compose`)
* Use port `5001` for API access

---

## 🚀 Future Improvements

* Add frontend (React)
* Deploy to cloud (AWS / Render)
* Use Redis for rate limiting
* Add environment variables (.env)

---

## 👨‍💻 Author

Guru Sekhar
ECE @ NIT Calicut
Aspiring Software Engineer 🚀

---

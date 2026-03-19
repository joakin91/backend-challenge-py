# 📄 README.md — Python REST API Boilerplate (FastAPI)

# 🚀 Python REST API Boilerplate (FastAPI)

A lightweight and clean REST API starter built with **FastAPI**.  
This project mirrors a minimal Express.js-style server structure: routing, controllers, environment config, and basic error handling.

Perfect for small services, prototypes, and scalable backends.

---

## 📁 Project Structure

``

python-api/
├── app/
│ ├── main.py
│ ├── routes/
│ │ └── index.py
│ ├── controllers/
│ │ └── health_controller.py
│ ├── middlewares/
│ │ └── error_handler.py
│ └── config/
│ └── env.py
├── requirements.txt
└── .env

``

---

## 🧰 Prerequisites

Make sure you have:

- **Python 3.10+**
- **pip**

Check versions:

```bash
python --version
pip --version
```

---

## 📦 Installation

1.  Install dependencies:

```bash
pip install -r requirements.txt
```

3.  Create a `.env` file:

<!---->

    PORT=3000

---

## ▶️ Running the App

Start the development server:

```bash
python -m uvicorn app.main:app --reload --port 3000
```

---

## 🌐 Available Endpoints

### **GET /api/health**

Returns a basic service health status.

**Example Response:**

```json
{
  "status": "ok",
  "timestamp": "Server is running"
}
```

---

### **Environment Configuration**

Loads environment variables using:

    app/config/env.py

---

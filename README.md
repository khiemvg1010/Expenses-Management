# 💰 Expenses Management App

A full-stack application built with FastAPI and Streamlit that helps users manage their personal income and expenses, featuring Firebase Authentication and Firestore database integration.

---

## 1. Student Information
- **Name:** Vương Đắc Gia Khiêm
- **ID:** 24120342  

---

## 2. Description
This project provides a complete web-based tool for personal finance tracking. Users can securely log in using Firebase Authentication, add new transactions (Income/Expense), view their transaction history, and visualize their spending habits. The backend API is built with FastAPI, while the interactive frontend is built with Streamlit.

---

## 3. Tech Stack
- Python  
- FastAPI  
- Streamlit
- Firebase Admin SDK (Firestore)
- Firebase Authentication

---

## 4. Installation Guide

### Prerequisites
Make sure you have [Python](https://www.python.org/downloads/) (version 3.8 - 3.11) installed on your system.

### Step 0: Open the project
Download or clone this repository to your computer. Open the project folder in your code editor and open a new Terminal inside that folder.

### Step 1: Create a virtual environment
It is highly recommended to use a virtual environment to prevent library conflicts. Run this command to create one named `venv`:

**Windows / macOS / Linux:**
```bash
python -m venv venv
```

### Step 2: Activate the virtual environment
You must activate the environment before installing the dependencies.

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```
*(Note: You should see `(venv)` appear at the beginning of your terminal line if activated successfully).*

### Step 3: Install dependencies
You need to install libraries for both the backend and frontend:
For Backend:
```bash
cd backend
pip install -r requirements.txt
```

For Frontend:
```bash
cd ../frontend
pip install -r requirements.txt
```

### Step 4: Configure Firebase  
  1. Place your firebase-key.json file inside the backend/ directory.
  2. Update the FIREBASE_API_KEY inside frontend/app.py with your actual Web API Key.

---

## 5. Run the Application
Ensure your virtual environment is activated. You need to run both the backend and frontend simultaneously using two separate terminals.
Terminal 1: Start Backend
```bash
cd backend
uvicorn main:app --reload --port 8000
```

Terminal 2: Start Frontend
```bash
cd frontend
streamlit run app.py
```

The web application will automatically open at: http://localhost:8501.

---

## 6. API Endpoints

- `GET /` → API introduction  
- `GET /health` → Health check  
- `GET /auth/me` → Get current authenticated user details
- `POST /expenses` → Create a new transaction (Income/Expense)
- `GET /expenses` → Retrieve all transactions for the current user

---

## 7. Example Usage

### Request (POST /expenses)
Note: Requires Authorization Header with Firebase ID Token.
```json
{
  "amount": 50000,
  "category": "Ăn uống",
  "type": "Chi",
  "note": "Phở bò"
}
```

### Response
```json
{
  "amount": 50000.0,
  "category": "Ăn uống",
  "type": "Chi",
  "note": "Phở bò",
  "id": "7abcde123456789",
  "timestamp": "2026-05-04T12:00:00.000000"
}
```

---

## 8. Video Demo
Watch the video below to see how the source code is structured, how to run the application, and a demonstration of the main features:

[![Video Demo API]](https://drive.google.com/file/d/1xwkBUZfGAfo6TaIwGCjGmBOhGF2DOpk3/view?usp=sharing)
# FaceLock System

A real-time Face Authentication System built using React, FastAPI, MediaPipe, and PostgreSQL.

The application allows users to:

* Register using their face and personal details.
* Detect faces using MediaPipe.
* Store user information in PostgreSQL.
* Authenticate users using facial detection.
* Generate JWT access tokens upon successful login.
* Display authenticated user information on the frontend.

---

## Tech Stack

### Frontend

* React+Vite
* React Router DOM
* Axios
* Tailwind CSS

### Backend

* FastAPI
* SQLAlchemy
* Pydantic
* JWT Authentication
* Requests

### Face Detection Service

* MediaPipe
* OpenCV
* NumPy

### Database

* PostgreSQL
* pgAdmin4

---

## Project Structure

```bash
facelock-system/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── Camera.jsx
│   │   │
│   │   ├── pages/
│   │   │   ├── Login.jsx
│   │   │   ├── Register.jsx
│   │   │   └── Dashboard.jsx
│   │   │
│   │   ├── App.jsx
│   │   └── main.jsx
│   │
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── app.py
│   ├── auth.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── requirements.txt
│   └── venv/
│
├── face_service/
│   ├── app.py
│   ├── requirements.txt
│   └── venv/
│
└── README.md
```

---

## Features

### User Registration

* Capture image using webcam.
* Detect face using MediaPipe.
* Store:

  * Name
  * Email
  * Base64 Encoded Image

### User Login

* Capture image.
* Validate face detection.
* Generate JWT Token.
* Return user details:

  * ID
  * Name
  * Email
  * Image

### Dashboard

After successful authentication:

* Redirect to Dashboard.
* Display:

  * User Name
  * User Image
  * Logout Button

---

## PostgreSQL Setup

### Step 1

Install:

* PostgreSQL
* pgAdmin4

### Step 2

Create Database:

```sql
CREATE DATABASE facelock;
```

### Step 3

Update `database.py`

```python
DATABASE_URL = (
    "postgresql://postgres:YOUR_PASSWORD@localhost:5432/facelock"
)
```

---

## Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run Backend:

```bash
uvicorn app:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Face Service Setup

Navigate to:

```bash
cd face_service
```

Create virtual environment:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

Install requirements:

```bash
pip install -r requirements.txt
```

Run Face Service:

```bash
uvicorn app:app --reload --port 8001
```

Face Service URL:

```text
http://127.0.0.1:8001
```

API Endpoint:

```text
POST /detect
```

---

## Frontend Setup

Navigate to:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Run application:

```bash
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

---

## Application Flow

```text
User Registration
        │
        ▼
Capture Image
        │
        ▼
MediaPipe Face Detection
        │
        ▼
Store User in PostgreSQL
        │
        ▼
Registration Successful
```

```text
User Login
     │
     ▼
Capture Image
     │
     ▼
MediaPipe Detection
     │
     ▼
Generate JWT Token
     │
     ▼
Return User Details
     │
     ▼
Redirect to Dashboard
```

---

## API Endpoints

| Method | Endpoint  | Description      |
| ------ | --------- | ---------------- |
| GET    | /         | API Health Check |
| POST   | /register | Register User    |
| POST   | /login    | Login User       |
| POST   | /detect   | Detect Face      |

---

## Example Login Response

```json
{
    "success": true,
    "message": "Login Successful",
    "token": "JWT_TOKEN",
    "user": {
        "id": 1,
        "name": "Abhishek Roy",
        "email": "abhishek@gmail.com",
        "image": "base64_image"
    }
}
```

---

## Running the Complete System

### Terminal 1

```bash
cd backend
venv\Scripts\activate
uvicorn app:app --reload
```

### Terminal 2

```bash
cd face_service
venv\Scripts\activate
uvicorn app:app --reload --port 8001
```

### Terminal 3

```bash
cd frontend
npm run dev
```

---

## Current Status

| Component              | Status    |
| ---------------------- | --------- |
| React Frontend         | Completed |
| FastAPI Backend        | Completed |
| MediaPipe Integration  | Completed |
| PostgreSQL Integration | Completed |
| JWT Authentication     | Completed |
| Face Detection API     | Completed |
| Dashboard Page         | Completed |
| Swagger Documentation  | Completed |

---

## Author

**Abhishek Roy**

* B.Tech CSE, Brainware University
* GitHub: Abhishek-Royy

---

## License

This project is developed for educational and learning purposes.
Improve my practice and efficiency.

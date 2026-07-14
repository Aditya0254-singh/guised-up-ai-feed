# 🚀 Guised-Up – AI-First Social Feed Platform

An AI-powered social feed platform built as part of the **Full-Stack Developer Take-Home Assignment**.

The project demonstrates a microservice-based architecture using **Laravel**, **FastAPI**, **PostgreSQL**, and **React Native**. Instead of ranking content purely by engagement metrics, the platform combines semantic relevance, relationship strength, authenticity, and freshness to generate meaningful feed recommendations.

---

# 🏗️ Architecture

```
                    React Native
                          │
                          │ REST API
                          ▼
                  Laravel Backend
          ┌─────────────────────────────┐
          │ Authentication              │
          │ Feed APIs                   │
          │ Search APIs                 │
          │ Posts                       │
          │ Interactions                │
          └─────────────────────────────┘
                          │
                    PythonAIClient
                          │
                    HTTP Requests
                          ▼
                  FastAPI AI Service
          ┌─────────────────────────────┐
          │ Embedding Service           │
          │ Semantic Search             │
          │ Feed Ranking                │
          │ Relationship Analysis       │
          │ Authenticity Analysis       │
          └─────────────────────────────┘
                          │
                          ▼
                    PostgreSQL
```

---

# ✨ Features

## Backend (Laravel)

- User Registration
- User Login / Logout
- Sanctum Authentication
- Create Posts
- Feed API
- Semantic Search API
- Interaction Tracking
- Service Layer Architecture
- API Resources
- PostgreSQL Integration

---

## AI Service (FastAPI)

- Embedding Generation
- Semantic Search
- Feed Ranking
- Relationship Scoring
- Authenticity Scoring
- Swagger Documentation
- Health Endpoint

---

## Mobile (React Native)

- Feed Screen
- Search Bar
- Feed Cards
- Infinite Scrolling
- Pull-to-Refresh
- Reaction Bar
- TypeScript

---

# 🛠 Tech Stack

## Backend

- Laravel 12/13
- PHP 8.3
- Sanctum
- PostgreSQL

## AI Service

- FastAPI
- Python 3.11
- Sentence Transformers
- NumPy
- Pydantic

## Frontend

- React Native
- TypeScript

---

# 📂 Repository Structure

```
Guised-Up/

backend/
    Laravel Application

ai-service/
    FastAPI AI Service

mobile/
    React Native Source

docs/
    Technical Solution Document

sql/
    SQL Challenge Answers
```

---

# ⚙️ Backend Setup

```bash
cd backend

composer install

cp .env.example .env

php artisan key:generate

php artisan migrate

php artisan serve
```

Backend runs on:

```
http://127.0.0.1:8000
```

---

# 🤖 AI Service Setup

```bash
cd ai-service

python -m venv .venv

.venv\Scripts\activate

pip install -r requirements.txt

uvicorn app.main:app --reload --port 8001
```

Swagger:

```
http://127.0.0.1:8001/docs
```

---

# 📱 Mobile

The repository contains the React Native source code under the `mobile/` directory.

The mobile application communicates with the Laravel backend through REST APIs.

---

# 🧠 AI Workflow

```
Create Post

↓

Laravel

↓

FastAPI

↓

Generate Embedding

↓

Store Metadata

↓

Feed Ranking

↓

Semantic Search

↓

Return Ranked Results
```

---

# 📄 Documentation

Additional documentation is available in:

```
docs/TSD.md
```

---

# 🗄 SQL Solutions

SQL challenge answers are provided in:

```
sql/queries.sql
```

---

# 📹 Demo

The application demonstrates:

- Authentication
- Feed Generation
- Semantic Search
- AI Ranking
- FastAPI Integration
- React Native Feed UI

---

# 👨‍💻 Author

**Aditya Kumar Singh**

- B.Tech Computer Science & Engineering
- Full Stack Developer

GitHub:
https://github.com/Aditya0254-singh

LinkedIn:
https://www.linkedin.com/in/aditya-singh-baa980257

---

# 📌 Notes

This project was developed as a technical assignment to demonstrate full-stack development skills, AI service integration, and clean software architecture using modern technologies.
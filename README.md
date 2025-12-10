# 🚀 IntelNews - Automated Threat Intelligence Platform

**IntelNews** is a production-ready monolithic application designed to automate the ingestion, classification, and visualization of global tech news. It acts as a Threat Intelligence Platform (TIP) that filters noise and highlights critical security risks using Natural Language Processing (NLP).

[Image of threat intelligence platform dashboard]

## 🏗️ Architecture & System Design

This project moves away from micro-frameworks to a robust **"Batteries-Included" Monolithic Architecture** using Django, optimized for high throughput and asynchronous processing.

* **Core Backend:** Django 5.0 (Python).
* **Database:** PostgreSQL (Star Schema Design).
* **Async Processing:** Celery + Redis (Event-Driven Architecture).
* **AI Engine:** NLTK (VADER Sentiment Analysis + Keyword Heuristics).
* **Infrastructure:** Docker & Docker Compose.
* **Gateway:** Nginx (Reverse Proxy).
* **Deployment:** AWS EC2 (Free Tier Optimized with Swap Memory).

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Framework** | Django 5.0 | Core logic, ORM, Admin Panel, and Template Rendering. |
| **Database** | PostgreSQL 15 | Persistent storage using Relational Modeling. |
| **Broker** | Redis 7 | Message broker for decoupling HTTP requests from AI tasks. |
| **Workers** | Celery 5 | Distributed task queue for background news fetching & AI analysis. |
| **AI/ML** | NLTK (VADER) | Sentiment analysis and risk scoring (Low/Medium/High/Critical). |
| **Frontend** | Django DTL | Server-Side Rendered (SSR) Dashboard with HTML5/CSS3. |
| **DevOps** | Docker & Nginx | Containerization and Production-grade Web Server. |

---

## 📂 Project Structure

The project follows **Clean Architecture** principles within Django, separating Business Logic (Services) and Queries (Selectors) from Views.

```bash
IntelNews/
├── backend/
│   ├── config/              # Project Settings (Settings, Celery App)
│   ├── newstracker/         # Main Domain App
│   │   ├── tasks.py         # Celery Tasks (ETL & AI Logic)
│   │   ├── models.py        # Database Schema (Fact & Dimension Tables)
│   │   ├── selectors.py     # Read Logic (Optimized Queries)
│   │   ├── services.py      # Write Logic (Business Rules)
│   │   └── views.py         # HTTP Handlers
│   ├── Dockerfile
│   └── requirements.txt
├── nginx/                   # Reverse Proxy Configuration
├── docker-compose.yml       # Orchestration for (Web, DB, Redis, Celery, Nginx)
└── .gitignore
```

⚡ Key Features
Automated ETL Pipeline: Fetches news from RSS feeds (e.g., CNN Tech) asynchronously.

Real-Time AI Analysis:

Calculates Sentiment Score (-1.0 to +1.0) using VADER.

Classifies Risk Levels (Critical, High, Medium, Low) based on security keywords and sentiment.

Interactive Dashboard: Displays live statistics and processed intelligence without React/Vue overhead.

Production Deployment: Fully containerized and deployed on AWS EC2 with Nginx routing.

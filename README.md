# ⚡ High-Performance Asynchronous FastAPI Service

[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-009688.svg?style=flat-round&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Docker](https://img.shields.io/badge/Docker-Container-2496ED.svg?style=flat-round&logo=docker&logoColor=white)](https://www.docker.com)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg?style=flat-round&logo=python&logoColor=white)](https://www.python.org)
[![Swagger](https://img.shields.io/badge/OpenAPI-Docs-green.svg?style=flat-round&logo=swagger)](https://swagger.io)
[![License](https://img.shields.io/badge/License-MIT-blue.svg?style=flat-round)](https://opensource.org/licenses/MIT)

A modern, high-performance, asynchronous REST API boilerplate and service. Built using **FastAPI**, **Pydantic v2**, and fully containerized with **Docker**, this microservice is optimized for production-grade integrations, robust parameter validations, and automatic high-speed interactive API documentations.

![FastAPI Gig Portfolio Banner](assets/fastapi_gig_banner.png)

---

## 🌟 Service Pillars

This FastAPI service provides an elite foundation for scalable, high-concurrency web APIs:

### ⚡ 1. Asynchronous Python Stack
- **High Concurrency:** Powered by Uvicorn and Starlette ASGI frameworks, enabling asynchronous request handling with near-native performance.
- **Robust Schema Validation:** Utilizes Pydantic to enforce strict data schemas on all JSON request payloads, auto-generating descriptive validation errors.

### 🐳 2. Production Dockerization
- **Slim Base Layers:** Packaged using a custom, secure `Dockerfile` targeting slim Alpine/Debian-slim python runtimes.
- **Caching Optimizations:** Structured container layering caches Python dependencies separately, enabling sub-second redeployments.

### ⚙️ 3. Automatic OpenAPI Specs
- **Instant Documentation:** Interactive Swagger UI (`/docs`) and ReDoc (`/redoc`) terminals are compiled on the fly directly from the Pydantic type annotations.

---

## 🏗️ Request & OpenAPI Flow

```mermaid
graph TD
    %% Nodes
    A[📱 Client Application] -->|JSON POST Request| B[⚡ ASGI Server: Uvicorn]
    B -->|Route Check| C{⚡ FastAPI Engine}
    C -->|Schema Validation| D[🛡️ Pydantic Model Validation]
    D -->|Fail: 422 Unprocessable| E[❌ Automatic Error Response]
    D -->|Pass: Asynchronous Exec| F[⚙️ API Endpoint Handler]
    F -->|Serialized JSON Response| A

    %% Docs
    C -->|Metadata Output| G[📖 Dynamic OpenAPI Docs: /docs]

    %% Styles
    classDef highlight fill:#009688,stroke:#00796B,stroke-width:2px,color:#fff;
    classDef logic fill:#E91E63,stroke:#C2185B,stroke-width:2px,color:#fff;
    classDef error fill:#F44336,stroke:#D32F2F,stroke-width:2px,color:#fff;
    class C,G highlight;
    class D,F logic;
    class E error;
```

---

## 📂 Project Directory Mapping

```text
FastAPI Gig/ (Project Root)
├── assets/                     # Branding banner & visual assets
├── app/                        # Main application folder
│   ├── __init__.py
│   ├── main.py                 # FastAPI initialization & routing
│   └── config.py               # Environment configuration settings
├── Dockerfile                  # Container build instructions
├── requirements.txt            # Project python dependencies
├── .env.example                # Mock environments configurations
└── .gitignore                  # Caches, environment secrets, and local folders
```

---

## ⚡ Getting Started

### Prerequisites
- [Python 3.10 or higher](https://www.python.org/downloads/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Optional, for containerized execution)

---

### 💻 Part 1: Local Development Setup

1. **Clone & Navigate:**
   ```bash
   cd "FastAPI Gig"
   ```

2. **Set Up a Virtual Environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Async Dev Server:**
   ```bash
   uvicorn app.main:app --reload
   ```
   *The active endpoints will launch on `http://localhost:8000`. Access the interactive Swagger UI panel at `http://localhost:8000/docs`.*

---

### 🐳 Part 2: Containerized Docker Execution

1. **Build the Docker Image:**
   ```bash
   docker build -t fastapi-service:latest .
   ```

2. **Run the Containerized Service:**
   ```bash
   docker run -p 8000:8000 --env-file .env fastapi-service:latest
   ```
   *This securely starts the service within a standalone, high-performance Linux container.*

---

## 🛡️ License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

# Fake News Detector

A full-stack application that analyzes news text and classifies it as **FAKE** or **REAL** using a machine learning model. The system is built as a three-tier architecture: a Next.js frontend, a Spring Boot API gateway, and a Python FastAPI ML service.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Running with Docker](#running-with-docker)
- [ML Model Training](#ml-model-training)
- [API Reference](#api-reference)
- [Configuration](#configuration)
- [Development](#development)

---

## Overview

**Fake News Detector** lets users paste news text into a web interface and receive an instant classification (FAKE or REAL) with a confidence score. The backend orchestrates a Java web service that calls a Python ML service; the ML service uses a scikit-learn pipeline (TF-IDF + Logistic Regression) trained on labeled news data.

### Features

- **Text analysis**: Submit any news article or snippet and get a label and confidence score.
- **Retry logic**: The web service retries ML API calls up to 3 times for resilience.
- **Simple UI**: Single-page app with textarea, analyze button, and result display.
- **Docker support**: Backend (web + ML) can run via Docker Compose; frontend runs separately.

---

## Architecture

```
┌─────────────────┐     POST /api/analyze      ┌─────────────────┐     POST /predict      ┌─────────────────┐
│                 │  ───────────────────────►  │                 │  ──────────────────►  │                 │
│   Frontend      │  { text }                   │   Web Service   │  { text }             │   ML Service    │
│   (Next.js)     │  ◄───────────────────────  │   (Spring Boot) │  ◄──────────────────  │   (FastAPI)     │
│   :3000         │  { label, confidence }      │   :8080         │  { label, confidence }│   :8000         │
└─────────────────┘                            └─────────────────┘                       └─────────────────┘
```

- **Frontend** (port 3000): Next.js 16 + React 19, Tailwind CSS. Calls the web service to analyze text.
- **Web Service** (port 8080): Spring Boot 3.5, exposes `/api/analyze`, forwards requests to the ML service with retries.
- **ML Service** (port 8000): FastAPI, loads a pre-trained scikit-learn pipeline from disk, exposes `/predict`.

---

## Tech Stack

| Layer        | Technology |
|-------------|------------|
| Frontend    | Next.js 16, React 19, TypeScript, Tailwind CSS 4 |
| Web API     | Java 17, Spring Boot 3.5, RestTemplate |
| ML API     | Python 3.10, FastAPI, scikit-learn, joblib |
| Containers  | Docker, Docker Compose |

---

## Prerequisites

- **Node.js** 18+ and **npm** (for frontend)
- **Java 17** and **Maven** (for web service)
- **Python 3.10+** (for ML service; virtualenv recommended)
- **Docker** and **Docker Compose** (optional, for backend only)

---

## Project Structure

```
news/
├── frontend/                 # Next.js app
│   ├── src/
│   │   ├── app/              # App router pages & layout
│   │   └── lib/              # API client (analyzeText)
│   └── package.json
├── backend/
│   ├── docker-compose.yml    # ML + Web services
│   ├── ml-service/           # Python ML API
│   │   ├── src/
│   │   │   ├── api.py        # FastAPI app, /predict
│   │   │   ├── config.py     # DATA_PATH, MODEL_PATH
│   │   │   ├── train.py      # Train pipeline, save model
│   │   │   ├── evaluate.py   # Metrics on dataset
│   │   │   └── preprocessing.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   └── web-service/          # Spring Boot API
│       ├── src/main/java/.../controller/AnalyzeController.java
│       ├── src/main/java/.../service/AnalyzeService.java
│       ├── src/main/java/.../service/MlClientService.java
│       ├── Dockerfile
│       └── pom.xml
└── README.md
```

---

## Getting Started

### 1. ML Service (Python)

The ML API expects a trained model at `ml-service/models/fake_news_model.joblib`. You must train (and optionally evaluate) the model before starting the API. See [ML Model Training](#ml-model-training).

```bash
cd backend/ml-service
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# After adding data and training (see below):
python -m uvicorn src.api:app --host 0.0.0.0 --port 8000
```

### 2. Web Service (Java)

Build and run the Spring Boot app (ML service must be reachable at `http://localhost:8000`):

```bash
cd backend/web-service
./mvnw clean package
./mvnw spring-boot:run
```

Or run the packaged JAR:

```bash
java -jar target/web-service-0.0.1-SNAPSHOT.jar
```

### 3. Frontend (Next.js)

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000), paste news text, click **Analyze**, and view the label and confidence.

---

## Running with Docker

Docker Compose runs only the **backend** (ML + Web). The frontend is not included and should be run locally as above.

**ML service:** The image must be built with a trained model present (e.g. run `train.py` locally so that `ml-service/models/fake_news_model.joblib` exists), then build so the model is copied into the image.

```bash
cd backend
# Ensure model exists: train from ml-service (see ML Model Training)
docker compose up --build
```

- ML API: [http://localhost:8000](http://localhost:8000)
- Web API: [http://localhost:8080](http://localhost:8080)

**Web service image:** The Dockerfile expects a pre-built JAR. Build the JAR first:

```bash
cd backend/web-service
./mvnw clean package -DskipTests
cd ..
docker compose up --build
```

The web service container uses host `ml-service` (Docker network). For the web service to reach the ML service when both run in Compose, ensure the Java app is configured to use `http://ml-service:8000` when running in Docker (e.g. via environment variable); the current code uses `http://localhost:8000`, which is correct when running everything on the host.

---

## ML Model Training

### Data

- Place your dataset at: `backend/ml-service/data/fake_news.csv`.
- Expected columns: at least `text` and `label`.
- `label` should be values that map to **FAKE** or **REAL** (e.g. `"fake"` / `"real"`, or `0` / `1`). The training script normalizes to `FAKE` / `REAL`.

### Train

From `backend/ml-service` (with venv activated and dependencies installed):

```bash
python -m src.train
```

This will:

- Load and clean text (lowercase, remove URLs, punctuation, stopwords).
- Split data 80/20, stratified.
- Train a pipeline: **TF-IDF** (max 5000 features, unigrams + bigrams) + **Logistic Regression**.
- Save the pipeline to `models/fake_news_model.joblib`.

### Evaluate

```bash
python -m src.evaluate
```

Prints accuracy, precision, recall, F1, and confusion matrix on the full dataset (using the same preprocessing as training).

### Dependencies

If `requirements.txt` is empty, install at least:

```text
fastapi
uvicorn
pydantic
scikit-learn
pandas
joblib
numpy
nltk
```

---

## API Reference

### Web Service (Spring Boot) — `http://localhost:8080`

| Method | Endpoint       | Body           | Description        |
|--------|----------------|----------------|--------------------|
| POST   | `/api/analyze` | `{ "text": "..." }` | Analyze text and return label + confidence. |

**Response:** `{ "label": "FAKE" | "REAL", "confidence": 0.95 }`

### ML Service (FastAPI) — `http://localhost:8000`

| Method | Endpoint   | Body           | Description     |
|--------|------------|----------------|-----------------|
| POST   | `/predict` | `{ "text": "..." }` | Run model and return label + confidence. |

**Response:** `{ "label": "FAKE" | "REAL", "confidence": 0.95 }`

- **400** if `text` is empty or only whitespace.

---

## Configuration

| Component   | File / Location              | Key settings |
|------------|------------------------------|--------------|
| Web service | `backend/web-service/src/main/resources/application.yml` | `server.port: 8080`, logging levels |
| Web service | `MlClientService.java`       | ML API URL: `http://localhost:8000/predict` (change for Docker to `http://ml-service:8000/predict` if needed) |
| Frontend   | `frontend/src/lib/api.ts`   | Web API base: `http://localhost:8080/api/analyze` |
| ML service | `backend/ml-service/src/config.py` | `DATA_PATH`, `MODEL_PATH` (paths relative to `ml-service` directory) |

---

## Development

- **Frontend:** `npm run dev` (Next.js dev server), `npm run build` / `npm run start` for production.
- **Web service:** `./mvnw spring-boot:run` or run from your IDE; tests: `./mvnw test`.
- **ML service:** Use a virtualenv; run `train.py` and `evaluate.py` as needed. API: `uvicorn src.api:app --reload --port 8000`.

For CORS, the web service allows `http://localhost:3000`; the frontend assumes the web service at `localhost:8080`. Adjust if you use different hosts or ports.

---

## License

This project is provided as-is for educational and demonstration purposes.

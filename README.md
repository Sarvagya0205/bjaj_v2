# BFHL Hierarchy Processor

Full-stack application for the **Chitkara Full Stack Engineering Challenge**. Parses directed edges, validates input, detects cycles, builds hierarchies, and visualises tree structures.

## Tech Stack

| Layer    | Technology                   |
| -------- | ---------------------------- |
| Backend  | FastAPI (Python 3.12)        |
| Frontend | React + Vite + TailwindCSS 4 |
| Testing  | pytest + httpx               |
| Deploy   | Docker + Docker Compose      |

---

## Quick Start

### Prerequisites

- Python 3.12+
- Node.js 20+
- (Optional) Docker & Docker Compose

### 1. Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your details

# Run server
uvicorn app.main:app --reload
```

Backend runs at **http://localhost:8000**

### 2. Frontend

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env

# Run dev server
npm run dev
```

Frontend runs at **http://localhost:5173**

### 3. Docker (full stack)

```bash
docker compose up --build
```

- Backend: **http://localhost:8000**
- Frontend: **http://localhost:3000**

---

## Environment Variables

### Backend (`backend/.env`)

| Variable      | Description          | Default                    |
| ------------- | -------------------- | -------------------------- |
| `USER_ID`     | Your user identifier | `sarvagyasharma_ddmmyyyy`  |
| `EMAIL`       | College email        | `REPLACE_ME`               |
| `ROLL_NUMBER` | College roll number  | `REPLACE_ME`               |

### Frontend (`frontend/.env`)

| Variable       | Description     | Default                |
| -------------- | --------------- | ---------------------- |
| `VITE_API_URL` | Backend API URL | `http://localhost:8000` |

---

## API Reference

### `POST /bfhl`

**Request:**

```json
{
  "data": ["A->B", "A->C", "B->D"]
}
```

**Response:**

```json
{
  "user_id": "sarvagyasharma_ddmmyyyy",
  "email_id": "REPLACE_ME",
  "college_roll_number": "REPLACE_ME",
  "hierarchies": [
    {
      "root": "A",
      "tree": {
        "A": {
          "B": { "D": {} },
          "C": {}
        }
      },
      "has_cycle": false,
      "depth": 3
    }
  ],
  "invalid_entries": [],
  "duplicate_edges": [],
  "summary": {
    "total_trees": 1,
    "total_cycles": 0,
    "largest_tree_root": "A"
  }
}
```

---

## Testing

```bash
cd backend
source venv/bin/activate
python -m pytest tests/ -v
```

---

## Project Structure

```
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app
│   │   ├── config.py            # Environment config
│   │   ├── routes/
│   │   │   └── bfhl.py          # POST /bfhl endpoint
│   │   ├── services/
│   │   │   └── hierarchy_service.py  # Core graph logic
│   │   └── models/
│   │       └── schemas.py       # Pydantic models
│   ├── tests/
│   │   └── test_hierarchy.py    # 47 test cases
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── pages/               # Dashboard page
│   │   ├── services/            # Axios API layer
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── index.html
│   ├── Dockerfile
│   └── .env.example
│
├── docker-compose.yml
└── README.md
```

---

## Features

- ✅ Edge validation (A-Z → A-Z format)
- ✅ Duplicate edge detection
- ✅ Multi-parent resolution (first parent wins)
- ✅ Forest support (multiple independent trees)
- ✅ DFS cycle detection
- ✅ Recursive tree building with nested JSON
- ✅ Depth calculation
- ✅ Summary generation with tie-breaking
- ✅ Professional glassmorphism dashboard UI
- ✅ Recursive ASCII-tree visualisation
- ✅ Responsive mobile-first design
- ✅ Docker deployment ready

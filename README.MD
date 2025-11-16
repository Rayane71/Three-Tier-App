# Three-Tier App

This is a simple **three-tier application** built using Docker and Docker Compose. It demonstrates a frontend (Nginx), backend (Flask), and database (PostgreSQL) setup.

---

## Folder Structure
│ docker-compose.yml
│ README.md
│
├── frontend/
│ ├── Dockerfile
│ └── index.html
│
├── backend/
│ ├── Dockerfile
│ ├── app.py
│ └── requirements.txt
│
└── db/
├── Dockerfile
└── init.sql


---

## Services

### 1. Database (PostgreSQL)
- Runs on port `5432`.
- Database: `mydb`, user: `admin`, password: `admin`.
- Initialized with a `messages` table and one row of sample data.
- Dockerfile: `db/Dockerfile`
- SQL initialization: `db/init.sql`

### 2. Backend (Flask)
- Runs on port `5000`.
- Provides `/message` endpoint that fetches data from the database.
- Dockerfile: `backend/Dockerfile`
- Python dependencies: `backend/requirements.txt`
- Application code: `backend/app.py`

### 3. Frontend (Nginx)
- Runs on port `8080`.
- Serves `index.html` which fetches message from the backend.
- Dockerfile: `frontend/Dockerfile`
- HTML file: `frontend/index.html`

---

## How to Run

1. Make sure **Docker** and **Docker Compose** are installed.
2. Open a terminal in the project root folder.
3. Run the following commands:

```bash
docker compose down --volumes
docker compose up --build
Open your browser and go to:

http://localhost:8080


You should see:

Message from Backend:
Hello from the database!
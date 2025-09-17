# Event Management Backend

This is the backend service for the **Event Management System**, built with **FastAPI** and **SQLAlchemy**. It provides APIs for managing events, users, and related operations.

---

## Project Structure

app/
├── database/
│ ├── base.py # SQLAlchemy base configuration
│ ├── models.py # ORM models
│ ├── schemas.py # Pydantic schemas
│ ├── session.py # Database connection/session management
│
├── routes/
│ └── events.py # API endpoints for event-related operations
│
└── main.py # Application entry point (FastAPI instance)



---

##  Tech Stack

- **Python 3.9+**
- **FastAPI** – for building APIs
- **SQLAlchemy** – ORM for database operations
- **Pydantic** – data validation
- **Uvicorn** – ASGI server

---

##  Getting Started

### 1. Clone the repository


git clone https://github.com/Nandhini052001/event_management.git
cd event_management
cd app

**2. Create a virtual environment and activate it**

python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

**3. Install dependencies**

pip install -r requirements.txt

fastapi
uvicorn
sqlalchemy
pydantic
python-dotenv

**4. Set environment variables**

Create a .env file in the root directory:


DATABASE_URL=sqlite:///./events.db  # Or your actual DB URL

**5. Run the application**

uvicorn app.main:app --reload

**API will be available at:** http://127.0.0.1:8000

**API Endpoints**

FastAPI automatically provides interactive docs at:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

**Features:**

Create, update, delete, and view events

Clean project structure with separation of concerns

Schema validation with Pydantic

Database session management via SQLAlchemy


**Related Projects**
Frontend Repository:
git@github.com:Nandhini052001/event_management_FE.git

** API Endpoints**
User Management

POST /events/user – Create a new user for login purposes

POST /events/login – Login and receive authentication token (if implemented)

** Event Management**

POST /events/ – Create a new event

GET /events/ – Get all events

**Attendee Registration**

POST /events/{event_id}/register – Register an attendee to an event (by event ID)

POST /events/{event_id}/attendee – Get all attendees of a specific event

POST /events/attendee – Get all attendees across all events

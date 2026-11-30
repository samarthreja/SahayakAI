from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SahayakAI",
    description="AI-Powered Cooperative Workforce & Services Platform",
    version="1.0.0"
)

# Allow our React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to SahayakAI",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/services")
def get_services():

    services = [
        {
            "id": 1,
            "name": "Plumber",
            "icon": "🔧",
            "description": "Water leakage, pipes and repairs"
        },
        {
            "id": 2,
            "name": "Electrician",
            "icon": "⚡",
            "description": "Electrical repairs and installations"
        },
        {
            "id": 3,
            "name": "Carpenter",
            "icon": "🪚",
            "description": "Furniture and woodwork"
        },
        {
            "id": 4,
            "name": "Cleaner",
            "icon": "🧹",
            "description": "Home cleaning services"
        },
        {
            "id": 5,
            "name": "Painter",
            "icon": "🎨",
            "description": "Painting and wall services"
        },
        {
            "id": 6,
            "name": "Gardener",
            "icon": "🌱",
            "description": "Garden maintenance"
        }
    ]

    return services


@app.get("/workers")
def get_workers():

    workers = [
        {
            "id": 1,
            "name": "Ramesh Kumar",
            "skill": "Plumber",
            "experience": 8,
            "rating": 4.8,
            "location": "Bhopal",
            "available": True
        },
        {
            "id": 2,
            "name": "Suresh Patel",
            "skill": "Electrician",
            "experience": 6,
            "rating": 4.7,
            "location": "Bhopal",
            "available": True
        },
        {
            "id": 3,
            "name": "Amit Sharma",
            "skill": "Carpenter",
            "experience": 5,
            "rating": 4.6,
            "location": "Bhopal",
            "available": True
        },
        {
            "id": 4,
            "name": "Rahul Verma",
            "skill": "Plumber",
            "experience": 4,
            "rating": 4.5,
            "location": "Bhopal",
            "available": True
        }
    ]

    return workers
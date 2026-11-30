from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel
from typing import Optional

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
    

class BookingRequest(BaseModel):
    customer_name: str
    phone: str
    service: str
    address: str
    scheduled_at: str
    description: Optional[str] = None

    
bookings = []
@app.post("/bookings")
def create_booking(booking: BookingRequest):

    new_booking = {
        "booking_id": len(bookings) + 1,
        "customer_name": booking.customer_name,
        "phone": booking.phone,
        "service": booking.service,
        "address": booking.address,
        "scheduled_at": booking.scheduled_at,
        "description": booking.description,
        "status": "pending"
    }

    bookings.append(new_booking)

    return {
        "message": "Booking created successfully",
        "booking": new_booking
    }

@app.get("/bookings")
def get_bookings():
    return bookings


class BookingStatusUpdate(BaseModel):
    status: str 


@app.patch("/bookings/{booking_id}")
def update_booking_status(
    booking_id: int,
    update: BookingStatusUpdate
):
    allowed_statuses = ["pending", "accepted", "rejected", "completed", "cancelled"]

    if update.status not in allowed_statuses:
        return {
            "error": "Invalid booking status"
        }

    for booking in bookings:
        if booking["booking_id"] == booking_id:
            booking["status"] = update.status

            return {
                "message": "Booking status updated successfully",
                "booking": booking
            }

    return {
        "error": "Booking not found"
    }      
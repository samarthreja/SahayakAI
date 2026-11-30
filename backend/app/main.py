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



worker_workload = {
    1: 0,
    2: 0,
    3: 0,
    4: 0
}
def calculate_worker_score(worker):

    rating_score = worker["rating"] / 5
    experience_score = min(worker["experience"] / 10, 1)

    workload = worker_workload.get(worker["id"], 0)
    workload_score = 1 / (1 + workload)

    final_score = (
        0.40 * 1 +
        0.25 * rating_score +
        0.20 * experience_score +
        0.15 * workload_score
    )

    return round(final_score * 100, 2) 
@app.get("/bookings/{booking_id}/recommend-workers")
def recommend_workers(booking_id: int):

    booking = next(
        (b for b in bookings if b["booking_id"] == booking_id),
        None
    )

    if booking is None:
        return {"error": "Booking not found"}

    suitable_workers = []

    for worker in get_workers():

        if (
            worker["skill"].lower() == booking["service"].lower()
            and worker["available"]
        ):

            score = calculate_worker_score(worker)

            suitable_workers.append({
                "worker_id": worker["id"],
                "worker_name": worker["name"],
                "skill": worker["skill"],
                "experience": worker["experience"],
                "rating": worker["rating"],
                "workload": worker_workload.get(worker["id"], 0),
                "match_score": score
            })

    suitable_workers.sort(
        key=lambda worker: worker["match_score"],
        reverse=True
    )

    return {
        "booking_id": booking_id,
        "service": booking["service"],
        "recommended_workers": suitable_workers
    }  


class WorkerAssignmentRequest(BaseModel):
    worker_id: int    

@app.post("/bookings/{booking_id}/assign")
def assign_worker(
    booking_id: int,
    assignment: WorkerAssignmentRequest
):
    # Find booking
    booking = next(
        (b for b in bookings if b["booking_id"] == booking_id),
        None
    )

    if booking is None:
        return {"error": "Booking not found"}

    # Find selected worker
    worker = next(
        (w for w in get_workers() if w["id"] == assignment.worker_id),
        None
    )

    if worker is None:
        return {"error": "Worker not found"}

    # Check skill compatibility
    if worker["skill"].lower() != booking["service"].lower():
        return {"error": "Worker does not have the required skill"}

    # Check availability
    if not worker["available"]:
        return {"error": "Worker is not available"}

    # Prevent duplicate assignment
    if booking.get("worker_id") is not None:
        return {"error": "A worker is already assigned"}

    # Assign worker
    booking["worker_id"] = worker["id"]
    booking["worker_name"] = worker["name"]
    booking["status"] = "assigned"

    # Update workload
    worker_workload[worker["id"]] = (
        worker_workload.get(worker["id"], 0) + 1
    )

    return {
        "message": "Worker assigned successfully",
        "booking": booking,
        "assigned_worker": worker,
        "updated_workload": worker_workload[worker["id"]]
    }         
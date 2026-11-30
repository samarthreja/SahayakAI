from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Worker, Booking 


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
def get_workers(db: Session = Depends(get_db)):
    workers = db.query(Worker).all()

    return [
        {
            "id": worker.id,
            "name": worker.name,
            "skill": worker.skill,
            "experience": worker.experience,
            "rating": worker.rating,
            "location": worker.location,
            "available": worker.available,
            "workload": worker.workload
        }
        for worker in workers
    ]
    

class BookingRequest(BaseModel):
    customer_name: str
    phone: str
    service: str
    address: str
    scheduled_at: str
    description: Optional[str] = None

    

@app.post("/bookings")
def create_booking(
    booking: BookingRequest,
    db: Session = Depends(get_db)
):
    new_booking = Booking(
        customer_name=booking.customer_name,
        phone=booking.phone,
        service=booking.service,
        address=booking.address,
        scheduled_at=booking.scheduled_at,
        description=booking.description,
        status="pending"
    )

    db.add(new_booking)
    db.commit()
    db.refresh(new_booking)

    return {
        "message": "Booking created successfully",
        "booking": {
            "booking_id": new_booking.booking_id,
            "customer_name": new_booking.customer_name,
            "phone": new_booking.phone,
            "service": new_booking.service,
            "address": new_booking.address,
            "scheduled_at": new_booking.scheduled_at,
            "description": new_booking.description,
            "status": new_booking.status
        }
    }

    
@app.get("/bookings")
def get_bookings(db: Session = Depends(get_db)):
    bookings = db.query(Booking).all()

    return bookings

class BookingStatusUpdate(BaseModel):
    status: str 


@app.patch("/bookings/{booking_id}")
def update_booking_status(
    booking_id: int,
    update: BookingStatusUpdate,
    db: Session = Depends(get_db)
):
    allowed_statuses = [
        "pending",
        "accepted",
        "rejected",
        "completed",
        "cancelled",
        "assigned"
    ]

    if update.status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid booking status"
        )

    booking = db.query(Booking).filter(
        Booking.booking_id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    booking.status = update.status

    db.commit()
    db.refresh(booking)

    return {
        "message": "Booking status updated successfully",
        "booking_id": booking.booking_id,
        "status": booking.status
    }      




def calculate_worker_score(worker):

    rating_score = worker.rating / 5
    experience_score = min(worker.experience / 10, 1)

    workload_score = 1 / (1 + worker.workload)

    final_score = (
        0.40 * 1 +
        0.25 * rating_score +
        0.20 * experience_score +
        0.15 * workload_score
    )

    return round(final_score * 100, 2)

@app.get("/bookings/{booking_id}/recommend-workers")
def recommend_workers(
    booking_id: int,
    db: Session = Depends(get_db)
):

    # Find booking in MySQL
    booking = db.query(Booking).filter(
        Booking.booking_id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    # Find suitable workers from MySQL
    workers = db.query(Worker).filter(
        Worker.skill == booking.service,
        Worker.available == True
    ).all()

    suitable_workers = []

    for worker in workers:

        score = calculate_worker_score(worker)

        suitable_workers.append({
            "worker_id": worker.id,
            "worker_name": worker.name,
            "skill": worker.skill,
            "experience": worker.experience,
            "rating": worker.rating,
            "workload": worker.workload,
            "match_score": score
        })

    # Highest matching score first
    suitable_workers.sort(
        key=lambda worker: worker["match_score"],
        reverse=True
    )

    return {
        "booking_id": booking.booking_id,
        "service": booking.service,
        "recommended_workers": suitable_workers
    }  



class WorkerAssignmentRequest(BaseModel):
    worker_id: int    

@app.post("/bookings/{booking_id}/assign")
def assign_worker(
    booking_id: int,
    assignment: WorkerAssignmentRequest,
    db: Session = Depends(get_db)
):
    # Find booking
    booking = db.query(Booking).filter(
        Booking.booking_id == booking_id
    ).first()

    if booking is None:
        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    # Prevent duplicate assignment
    if booking.worker_id is not None:
        raise HTTPException(
            status_code=400,
            detail="A worker is already assigned"
        )

    # Find worker
    worker = db.query(Worker).filter(
        Worker.id == assignment.worker_id
    ).first()

    if worker is None:
        raise HTTPException(
            status_code=404,
            detail="Worker not found"
        )

    # Check skill compatibility
    if worker.skill.lower() != booking.service.lower():
        raise HTTPException(
            status_code=400,
            detail="Worker does not have the required skill"
        )

    # Check availability
    if not worker.available:
        raise HTTPException(
            status_code=400,
            detail="Worker is not available"
        )

    # Assign worker
    booking.worker_id = worker.id
    booking.status = "assigned"

    # Increase workload in MySQL
    worker.workload += 1

    db.commit()
    db.refresh(booking)
    db.refresh(worker)

    return {
        "message": "Worker assigned successfully",
        "booking_id": booking.booking_id,
        "assigned_worker": {
            "id": worker.id,
            "name": worker.name,
            "skill": worker.skill,
            "workload": worker.workload
        },
        "booking_status": booking.status
    }         
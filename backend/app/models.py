
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from app.database import Base


class Worker(Base):
    __tablename__ = "workers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    skill = Column(String(100), nullable=False)
    experience = Column(Integer, default=0)
    rating = Column(Float, default=0.0)
    location = Column(String(100))
    available = Column(Boolean, default=True)
    workload = Column(Integer, default=0)


class Booking(Base):
    __tablename__ = "bookings"

    booking_id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    service = Column(String(100), nullable=False)
    address = Column(String(255), nullable=False)
    scheduled_at = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    status = Column(String(30), default="pending")

    worker_id = Column(
        Integer,
        ForeignKey("workers.id"),
        nullable=True
    )


from app.database import SessionLocal
from app.models import Worker


def seed_workers():
    db = SessionLocal()

    try:
        existing_workers = db.query(Worker).count()

        if existing_workers > 0:
            print("Workers already exist. Skipping insertion.")
            return

        workers = [
            Worker(
                id=1,
                name="Ramesh Kumar",
                skill="Plumber",
                experience=8,
                rating=4.8,
                location="Bhopal",
                available=True,
                workload=0
            ),
            Worker(
                id=2,
                name="Suresh Patel",
                skill="Electrician",
                experience=6,
                rating=4.7,
                location="Bhopal",
                available=True,
                workload=0
            ),
            Worker(
                id=3,
                name="Amit Sharma",
                skill="Carpenter",
                experience=5,
                rating=4.6,
                location="Bhopal",
                available=True,
                workload=0
            ),
            Worker(
                id=4,
                name="Rahul Verma",
                skill="Plumber",
                experience=4,
                rating=4.5,
                location="Bhopal",
                available=True,
                workload=0
            )
        ]

        db.add_all(workers)
        db.commit()

        print("Four demo workers inserted successfully!")

    except Exception as error:
        db.rollback()
        print("Error:", error)

    finally:
        db.close()


if __name__ == "__main__":
    seed_workers()

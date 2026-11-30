
from app.database import engine, Base
from app import models

def initialize_database():
    Base.metadata.create_all(bind=engine)
    print("SahayakAI database tables created successfully!")

if __name__ == "__main__":
    initialize_database()

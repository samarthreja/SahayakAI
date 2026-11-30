from app.database import engine

try:
    with engine.connect() as connection:
        print("MySQL connection successful!")
        print("Connected to SahayakAI database.")
except Exception as error:
    print("Database connection failed:")
    print(error)

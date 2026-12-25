from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Update the password if yours differs (default Postgres.app user is your Mac username, no password)
DATABASE_URL = "postgresql://localhost:5432/library_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
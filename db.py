from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

# Подключение к БД SQLite
DATABASE_URL = "sqlite:///app.db"

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    """Создание таблиц в базе данных."""
    Base.metadata.create_all(bind=engine)

def get_session():
    """Получение сессии БД."""
    return SessionLocal()

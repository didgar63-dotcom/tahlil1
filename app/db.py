from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app import settings
_engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
def init_tables():
    with _engine.connect() as conn:
        conn.execute(text('SELECT 1'))

# database/models.py
import os
from datetime import datetime

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///instagram_workflow.db")

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()

class Photo(Base):
    __tablename__ = 'photos'
    
    id = Column(Integer, primary_key=True)
    filename = Column(String(255), unique=True)
    filepath = Column(String(500))
    caption = Column(Text)
    hashtags = Column(Text)
    status = Column(String(20))  # pending, approved, posted, failed
    scheduled_time = Column(DateTime)
    posted_time = Column(DateTime)
    instagram_post_id = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)


def init_db():
    """Create all tables if they don't already exist."""
    Base.metadata.create_all(engine)

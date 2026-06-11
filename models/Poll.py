from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base


class Poll(Base):
    __tablename__ = "polls"
    id = Column(Integer, primary_key=True, autoincrement=True)
    question = Column(String, nullable=False)
    status = Column(String, nullable=False)
    closes_at = Column(DateTime, nullable=True)
    options = relationship("Option", back_populates="poll", cascade="all, delete-orphan")

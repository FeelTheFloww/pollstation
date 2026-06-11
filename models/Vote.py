from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from database import Base

class Vote(Base):
    __tablename__ = "votes"
    id = Column(Integer, primary_key=True, autoincrement=True)
    poll_id = Column(Integer, ForeignKey("polls.id"), nullable=False)
    option_id = Column(Integer, ForeignKey("options.id"), nullable=False)
    option = relationship("Option", back_populates="votes")
    poll = relationship("Poll")
    voter_token = Column(String, nullable=False)
    __table_args__ = (
        UniqueConstraint('poll_id', 'voter_token', name='unique_vote_per_user'),
    )
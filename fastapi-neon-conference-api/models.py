from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Speaker(Base):
    __tablename__ = "speakers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    bio = Column(Text, nullable=False)
    company = Column(String, nullable=False)

    talks = relationship("Talk", back_populates="speaker", cascade="all, delete-orphan")


class Talk(Base):
    __tablename__ = "talks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)
    speaker_id = Column(Integer, ForeignKey("speakers.id"), nullable=False)

    speaker = relationship("Speaker", back_populates="talks")

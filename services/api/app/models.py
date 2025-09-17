from sqlalchemy import (
    Column, String, Integer, Boolean, ForeignKey, JSON, DateTime
)
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Candidate(Base):
    __tablename__ = "candidates"
    id = Column(String, primary_key=True)
    name = Column(String)
    github_url = Column(String)

    identities = relationship("Identity", back_populates="candidate")
    evidence_items = relationship("EvidenceItem", back_populates="candidate")
    scores = relationship("Score", back_populates="candidate")

class Identity(Base):
    __tablename__ = "identities"
    id = Column(Integer, primary_key=True, autoincrement=True)
    candidate_id = Column(String, ForeignKey("candidates.id"))
    platform = Column(String)
    handle = Column(String)

    candidate = relationship("Candidate", back_populates="identities")

class EvidenceItem(Base):
    __tablename__ = "evidence_items"
    id = Column(Integer, primary_key=True, autoincrement=True)
    candidate_id = Column(String, ForeignKey("candidates.id"))
    source = Column(String)
    url = Column(String)
    date = Column(DateTime, default=datetime.utcnow)
    type = Column(String)
    snippet = Column(String)
    metrics = Column(JSON)

    candidate = relationship("Candidate", back_populates="evidence_items")

class Score(Base):
    __tablename__ = "scores"
    id = Column(Integer, primary_key=True, autoincrement=True)
    candidate_id = Column(String, ForeignKey("candidates.id"))
    category = Column(String)
    score = Column(Integer)
    evidence = Column(JSON)

    candidate = relationship("Candidate", back_populates="scores")

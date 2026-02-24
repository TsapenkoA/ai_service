from sqlalchemy import Column, Integer, String, Float, Enum, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum


class LeadSource(str, enum.Enum):
    scanner = "scanner"
    partner = "partner"
    manual = "manual"


class LeadStageCold(str, enum.Enum):
    new = "new"
    contacted = "contacted"
    qualified = "qualified"
    transferred = "transferred"
    lost = "lost"


class LeadStageSales(str, enum.Enum):
    new = "new"
    kyc = "kyc"
    agreement = "agreement"
    paid = "paid"
    lost = "lost"


class BusinessDomain(str, enum.Enum):
    first = "first"
    second = "second"
    third = "third"


class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String(20), nullable=False)
    stage_cold = Column(String(20), default="new")
    stage_sales = Column(String(20), nullable=True)
    business_domain = Column(String(20), nullable=True)
    activity = Column(Integer, default=0)
    ai_score = Column(Float, nullable=True)
    ai_recommendation = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    sale = relationship("Sale", back_populates="lead", uselist=False)


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    lead_id = Column(Integer, ForeignKey("leads.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    lead = relationship("Lead", back_populates="sale")

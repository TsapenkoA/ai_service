from pydantic import BaseModel
from typing import Optional
from enum import Enum
from pydantic import BaseModel, ConfigDict


class LeadSource(str, Enum):
    scanner = "scanner"
    partner = "partner"
    manual = "manual"


class BusinessDomain(str, Enum):
    first = "first"
    second = "second"
    third = "third"


class LeadCreate(BaseModel):
    source: LeadSource
    business_domain: Optional[BusinessDomain]


class LeadRead(BaseModel):
    id: int
    source: LeadSource
    stage_cold: str
    stage_sales: Optional[str]
    business_domain: Optional[BusinessDomain]
    activity: int
    ai_score: Optional[float]
    ai_recommendation: Optional[str]
    model_config = ConfigDict(from_attributes=True)


class AIAnalysisSchema(BaseModel):
    score: float
    recommendation: str
    reason: str

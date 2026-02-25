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
    source: str
    business_domain: Optional[str] = None


class LeadRead(BaseModel):
    id: int
    source: str
    stage_cold: str
    stage_sales: Optional[str]
    business_domain: Optional[str]
    activity: int
    ai_score: Optional[float]
    ai_recommendation: Optional[str]
    model_config = ConfigDict(from_attributes=True)


class AIAnalysisSchema(BaseModel):
    score: float
    recommendation: str
    reason: str

from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Lead, Sale
from app.schemas import LeadCreate


async def create_lead(db: AsyncSession, lead_in: LeadCreate) -> Lead:
    valid_sources = {"scanner", "partner", "manual"}
    valid_domains = {"first", "second", "third"}

    lead = Lead(
        source=lead_in.source if lead_in.source in valid_sources else "scanner",
        business_domain=lead_in.business_domain if lead_in.business_domain in valid_domains else None
    )
    db.add(lead)
    await db.commit()
    await db.refresh(lead)
    return lead


async def get_lead(db: AsyncSession, lead_id: int) -> Lead | None:
    result = await db.execute(select(Lead).where(Lead.id == lead_id))
    return result.scalar_one_or_none()


async def save_ai_result(db: AsyncSession, lead: Lead, score: float, recommendation: str):
    lead.ai_score = score
    lead.ai_recommendation = recommendation
    db.add(lead)
    await db.commit()
    await db.refresh(lead)
    return lead


async def transfer_to_sale(db: AsyncSession, lead: Lead) -> Sale | None:
    from app.services.lead_service import can_transfer_to_sales

    if not can_transfer_to_sales(lead):
        return lead.ai_score and lead.ai_score >= 0.6 and lead.business_domain

    lead.stage_cold = "transferred"
    sale = Sale(lead=lead)
    db.add(sale)
    db.add(lead)
    await db.commit()
    await db.refresh(sale)
    return sale

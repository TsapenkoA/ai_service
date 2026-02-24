from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.schemas import LeadCreate, LeadRead, AIAnalysisSchema
from app.crud import create_lead, get_lead, save_ai_result, transfer_to_sale
from app.api.deps import get_db
from app.services import ai_service
from app.models import Lead


router = APIRouter()


@router.post("/leads/", response_model=LeadRead)
async def create_new_lead(
    lead_in: LeadCreate,
    db: AsyncSession = Depends(get_db)
):
    lead = await create_lead(db, lead_in)
    return lead


@router.post("/leads/{lead_id}/analyze/", response_model=AIAnalysisSchema)
async def analyze_lead_endpoint(
    lead_id: int,
    db: AsyncSession = Depends(get_db)
):

    lead = await get_lead(db, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    ai_result = await ai_service.analyze_lead(lead)
    await save_ai_result(
        db,
        lead,
        ai_result["score"],
        ai_result["recommendation"]
    )
    return ai_result


@router.post("/leads/{lead_id}/transfer/", response_model=LeadRead)
async def transfer_lead_endpoint(
    lead_id: int,
    db: AsyncSession = Depends(get_db)
):

    lead = await get_lead(db, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found")

    sale = await transfer_to_sale(db, lead)
    if not sale:
        raise HTTPException(status_code=400, detail="The lead cannot be transferred")
    return lead


@router.get("/leads/", response_model=list[LeadRead])
async def list_leads(db: AsyncSession = Depends(get_db)):

    result = await db.execute(select(Lead).order_by(Lead.created_at.desc()))
    leads = result.scalars().all()
    return leads

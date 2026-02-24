import pytest
from app.services import ai_service
from app.models import Lead, LeadSource, BusinessDomain


@pytest.mark.asyncio
async def test_analyze_lead_low_activity():
    lead = Lead(
        source=LeadSource.scanner,
        activity=0,
        business_domain=None
    )
    result = await ai_service.analyze_lead(lead)
    assert result["score"] == 0.1
    assert result["recommendation"] == "keep_in_cold"
    assert "activity=0" in result["reason"]


@pytest.mark.asyncio
async def test_analyze_lead_with_business_domain():
    lead = Lead(
        source=LeadSource.scanner,
        activity=0,
        business_domain=BusinessDomain.first
    )
    result = await ai_service.analyze_lead(lead)
    assert result["score"] == 0.4
    assert result["recommendation"] == "keep_in_cold"
    assert "domain=first" in result["reason"]


@pytest.mark.asyncio
async def test_analyze_lead_high_activity_and_domain():
    lead = Lead(
        source=LeadSource.scanner,
        activity=5,
        business_domain=BusinessDomain.first
    )
    result = await ai_service.analyze_lead(lead)
    assert result["score"] == 0.8
    assert result["recommendation"] == "transfer_to_sales"
    assert "activity=5" in result["reason"]

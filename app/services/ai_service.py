async def analyze_lead(lead):
    score = 0.1
    if lead.activity > 2:
        score += 0.4
    if lead.business_domain:
        score += 0.3

    recommendation = "transfer_to_sales" if score >= 0.6 else "keep_in_cold"
    reason = f"activity={lead.activity}, domain={lead.business_domain.value if lead.business_domain else None}"

    return {
        "score": round(score, 2),
        "recommendation": recommendation,
        "reason": reason
    }

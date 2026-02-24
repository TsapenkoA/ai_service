def can_transfer_to_sales(lead):
    return lead.ai_score and lead.ai_score >= 0.6 and lead.business_domain

def update_stage(lead, new_stage):

    cold_stages = ["new", "contacted", "qualified", "transferred", "lost"]
    sales_stages = ["new", "kyc", "agreement", "paid", "lost"]

    if lead.stage_cold in cold_stages and lead.stage_cold != "transferred":
        if cold_stages.index(new_stage) == cold_stages.index(lead.stage_cold) + 1:
            lead.stage_cold = new_stage
            return True
    elif lead.stage_sales in sales_stages and lead.stage_sales != "paid":
        if sales_stages.index(new_stage) == sales_stages.index(lead.stage_sales) + 1:
            lead.stage_sales = new_stage
            return True
    return False

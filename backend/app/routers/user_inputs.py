from fastapi import APIRouter, Depends
from datetime import datetime, timezone
from typing import Any
from bson import ObjectId

from app.db.mongo import get_db
from app.schemas.user_input import UserInputCreate, UserInputModel, UserInputResult, AllocationModel, SIPResult
from app.services.allocation import rule_based_allocation
from app.services.sip import estimate_portfolio_return, calculate_monthly_sip

router = APIRouter(prefix="/inputs", tags=["inputs"])


@router.post("", response_model=UserInputResult)
async def create_user_input(payload: UserInputCreate, db=Depends(get_db)) -> Any:
    doc = {
        "target_corpus": payload.target_corpus,
        "horizon": payload.horizon,
        "risk_profile": payload.risk_profile,
        "timestamp": datetime.now(timezone.utc),
    }
    result = await db["user_inputs"].insert_one(doc)

    allocation_dict = rule_based_allocation(payload.horizon, payload.risk_profile)
    expected_return = estimate_portfolio_return(allocation_dict)
    monthly_sip = calculate_monthly_sip(payload.target_corpus, payload.horizon, expected_return)

    user_input = UserInputModel(
        id=str(result.inserted_id),
        target_corpus=payload.target_corpus,
        horizon=payload.horizon,
        risk_profile=payload.risk_profile,
        timestamp=doc["timestamp"],
    )
    allocation = AllocationModel(**allocation_dict)
    sip = SIPResult(expected_return_annual=expected_return, monthly_sip=monthly_sip)

    notes = {
        "allocation_basis": "Rule-based grid by horizon and risk; Alts fixed at 10%.",
        "return_basis": "Fallback default annual returns used until yfinance integration is enabled.",
    }

    return UserInputResult(user_input=user_input, allocation=allocation, sip=sip, notes=notes)



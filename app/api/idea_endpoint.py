from fastapi import APIRouter, Depends, HTTPException
from app.services.llm import llm_services
from app.utils.models import InputRequest, IdeaResponse
from app.auth.auth_endpoints import verify_token
from app.auth.user_store import get_user_by_email


router = APIRouter()

@router.post("/v1/validate-idea", tags=['Validation'], response_model=IdeaResponse)
async def validate_idea(text: InputRequest, email: str = Depends(verify_token)):
    user = get_user_by_email(email)
    if not user:
        raise HTTPException(status_code=401, detail="User not found")

    input = text.query
    llm_result = await llm_services(input, user.id)
    return IdeaResponse(
        result=llm_result
        )
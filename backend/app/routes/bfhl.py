"""BFHL API route."""

from fastapi import APIRouter

from app.config import USER_ID, EMAIL, ROLL_NUMBER
from app.models.schemas import BFHLRequest, BFHLResponse
from app.services.hierarchy_service import process_hierarchy

router = APIRouter()


@router.post("/bfhl", response_model=BFHLResponse)
async def post_bfhl(request: BFHLRequest) -> BFHLResponse:
    """Process hierarchy data and return structured response."""
    result = process_hierarchy(request.data)

    return BFHLResponse(
        user_id=USER_ID,
        email_id=EMAIL,
        college_roll_number=ROLL_NUMBER,
        hierarchies=result["hierarchies"],
        invalid_entries=result["invalid_entries"],
        duplicate_edges=result["duplicate_edges"],
        summary=result["summary"],
    )

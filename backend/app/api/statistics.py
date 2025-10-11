from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def statistics_placeholder():
    return {"message": "Statistics endpoints placeholder"}
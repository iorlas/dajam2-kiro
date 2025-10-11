from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def vehicles_placeholder():
    return {"message": "Vehicles endpoints placeholder"}
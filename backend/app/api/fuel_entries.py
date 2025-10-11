from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def fuel_entries_placeholder():
    return {"message": "Fuel entries endpoints placeholder"}
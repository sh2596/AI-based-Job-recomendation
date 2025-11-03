from fastapi import APIRouter

router = APIRouter()

@router.get("/match")
def test_match():
    return {"msg": "match router working"}

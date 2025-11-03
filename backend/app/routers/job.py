from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def test_job():
    return {"msg": "job is working"}
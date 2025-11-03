from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def test_resume():
    return {"msg": "Resume route worrking"}
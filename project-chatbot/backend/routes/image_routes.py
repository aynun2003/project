from fastapi import APIRouter
from services.image_service import generate_image
from fastapi.responses import Response

router = APIRouter(prefix="/image")

@router.post("/")
def image(prompt: str):
    img = generate_image(prompt)
    return Response(content=img, media_type="image/png")

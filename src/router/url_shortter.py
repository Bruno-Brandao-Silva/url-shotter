from fastapi import APIRouter, HTTPException, status
from src.controllers.url_shortter import URLShortenerController
from fastapi.responses import RedirectResponse

router = APIRouter(prefix="/url", tags=["url"])


@router.get("/")
async def read_root():
    return {"message": "Welcome to the URL Shortener API!"}


@router.post("/shorten")
async def create_short_url(original_url: str):
    if not original_url.startswith("http"):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid URL"
        )
    result = URLShortenerController.shorten_url(original_url)
    return result


@router.get("/{short_code}")
async def redirect_to_url(short_code: str):
    try:
        URLShortenerController.increment_visit(short_code)
        original_url = URLShortenerController.get_target_url(short_code)
        return RedirectResponse(url=original_url)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="URL not found"
        )


@router.get("/info/{short_code}")
async def get_url_info(short_code: str):
    try:
        info = URLShortenerController.get_url_info(short_code)
        return info
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="URL not found"
        )

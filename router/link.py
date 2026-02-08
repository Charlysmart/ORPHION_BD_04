from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from database.session import get_db
from service.link import LinkCRUD
from sqlalchemy.ext.asyncio import AsyncSession
from utils.code_generator import code_generator


link_router = APIRouter()

link = LinkCRUD()

@link_router.post("/shorten_url")
async def url_shortner(url: str, db: AsyncSession = Depends(get_db)):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    code: str
    while True:
        code = code_generator()
        print("Code: ", code)
        check_code = await link.fetch_link(db, code)
        if not check_code:
            break
    url_info = {
        "url" : url,
        "code" : code
    }
    shortened_url = await link.add_link_db(db, **url_info)
    return shortened_url


@link_router.get("/analytics")
async def view_analytics(code:str, db: AsyncSession = Depends(get_db)):
    check_analytics = await link.fetch_link(db, code)
    if check_analytics is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")
    return check_analytics


@link_router.get("/{code}")
async def redirect_link(code:str, db: AsyncSession = Depends(get_db)):
    check_code = await link.fetch_link(db, code)
    if not check_code:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Link not found")
    update_count = await link.update_count(db, code)
    if update_count:
        return RedirectResponse(check_code.url)
    
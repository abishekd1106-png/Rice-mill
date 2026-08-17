from fastapi import APIRouter, Request, Form
from fastapi.responses import JSONResponse, FileResponse



from services.tts import generate_speech
from fastapi.templating import Jinja2Templates

from services.auth import check_login
from services.ai_engine import process_question
from services.stock_service import get_stock

router = APIRouter()

templates = Jinja2Templates(directory="templates")


from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(directory="templates")

@router.get("/assistant")
def assistant_page(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    return templates.TemplateResponse(
        request,
        "assistant.html",
        {
            "request": request
        }
    )



@router.post("/assistant/chat")
def assistant_chat(
    request: Request,
    question: str = Form(...)
):

    auth = check_login(request)

    if auth:
        return auth

    result = process_question(question)
    print("FINAL RESPONSE =", result)

    # If process_question() already returns a dictionary,
    # send it directly.
    if isinstance(result, dict):
        return JSONResponse(result)

    # Otherwise return normal text.
    return JSONResponse({
        "type": "text",
        "answer": result
    })

@router.post("/assistant/speak")
async def assistant_speak(
    request: Request,
    text: str = Form(...),
    language: str = Form("en")
):

    auth = check_login(request)

    if auth:
        return auth

    audio_path = await generate_speech(text, language)

    return FileResponse(
        audio_path,
        media_type="audio/mpeg",
        filename="speech.mp3"
    )


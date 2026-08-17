from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from services.auth import check_login
from services.password import verify_password

from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/", tags=["Login"])
def login_page(request: Request):

    # If already logged in, go directly to dashboard
    if "user_id" in request.session:

        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="login.html",
        context={
            "request": request,
            "error": ""
        }
    )


@router.post("/login")
def login(

    request: Request,

    username: str = Form(...),

    password: str = Form(...)

):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            USER_ID,
            USERNAME,
            PASSWORD,
            FULL_NAME,
            ROLE

        FROM USERS

        WHERE USERNAME=:1
        

    """,

    (
        username,
        
    ))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:

        if user and verify_password(password, user[2]):

        # Store user information in session
            request.session["user_id"] = user[0]
            request.session["username"] = user[1]
            request.session["full_name"] = user[3]
            request.session["role"] = user[4]

            return RedirectResponse(
                url="/dashboard",
                status_code=303
            )

    return templates.TemplateResponse(

        request=request,

        name="login.html",

        context={

            "request": request,

            "error": "Invalid Username or Password"

        }

    )

@router.get("/logout")
def logout(request: Request):

    request.session.clear()

    return RedirectResponse(
        url="/",
        status_code=303
    )
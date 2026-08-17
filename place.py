from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from services.auth import check_login
from httpcore import request
from services.role import require_admin



from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# ===========================
# Place List
# ===========================
@router.get("/places", response_class=HTMLResponse)
def places(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            PLACE_ID,
            PLACE_NAME
        FROM PLACES
        ORDER BY PLACE_ID
    """)

    rows = cursor.fetchall()

    place_list = []

    for row in rows:

        place_list.append({

            "id": row[0],
            "name": row[1]

        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="places.html",
        context={
            "request": request,
            "places": place_list
        }
    )


# ===========================
# Add Place
# ===========================
@router.get("/places/add", response_class=HTMLResponse)
def add_place(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    return templates.TemplateResponse(
        request=request,
        name="add_place.html",
        context={"request": request}
    )


@router.post("/places/add")
def save_place(request: Request,

    place_name: str = Form(...)

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO PLACES
        (
            PLACE_NAME
        )

        VALUES
        (
            :1
        )

    """,
    (
        place_name,
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/places",
        status_code=303
    )


# ===========================
# Edit Place
# ===========================
@router.get("/places/edit/{place_id}", response_class=HTMLResponse)
def edit_place(request: Request, place_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            PLACE_ID,
            PLACE_NAME
        FROM PLACES
        WHERE PLACE_ID=:1
    """, (place_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_place.html",
        context={
            "request": request,
            "place": {
                "id": row[0],
                "name": row[1]
            }
        }
    )


@router.post("/places/edit/{place_id}")
def update_place(
    request: Request,
    place_id: int,
    place_name: str = Form(...)

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        UPDATE PLACES

        SET

        PLACE_NAME=:1

        WHERE PLACE_ID=:2

    """,
    (
        place_name,
        place_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/places",
        status_code=303
    )


# ===========================
# Delete Place
# ===========================
@router.get("/places/delete/{place_id}")
def delete_place(request: Request, place_id: int):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin



    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        DELETE FROM PLACES

        WHERE PLACE_ID=:1

    """,
    (place_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/places",
        status_code=303
    )
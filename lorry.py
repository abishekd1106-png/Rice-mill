from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from httpcore import request
from services.auth import check_login
from services.role import require_admin


from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")

@router.get("/lorries", response_class=HTMLResponse)
def lorries(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            LORRY_ID,
            LORRY_NUMBER,
            DRIVER_NAME,
            DRIVER_MOBILE
        FROM LORRIES
        ORDER BY LORRY_ID
    """)

    rows = cursor.fetchall()

    lorry_list = []

    for row in rows:

        lorry_list.append({

            "id": row[0],
            "number": row[1],
            "driver": row[2],
            "mobile": row[3]

        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="lorries.html",
        context={
            "request": request,
            "lorries": lorry_list
        }
    )

@router.get("/lorries/add", response_class=HTMLResponse)
def add_lorry(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    return templates.TemplateResponse(
        request=request,
        name="add_lorry.html",
        context={"request": request}
    )

@router.post("/lorries/add")
def save_lorry(

    lorry_number: str = Form(...),
    driver_name: str = Form(...),
    driver_mobile: str = Form(...)

):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO LORRIES
        (
            LORRY_NUMBER,
            DRIVER_NAME,
            DRIVER_MOBILE
        )
        VALUES
        (
            :1,
            :2,
            :3
        )
    """,
    (
        lorry_number,
        driver_name,
        driver_mobile
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/lorries",
        status_code=303
    )

@router.get("/lorries/edit/{lorry_id}", response_class=HTMLResponse)
def edit_lorry(request: Request, lorry_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            LORRY_ID,
            LORRY_NUMBER,
            DRIVER_NAME,
            DRIVER_MOBILE
        FROM LORRIES
        WHERE LORRY_ID = :1
    """, (lorry_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_lorry.html",
        context={
            "request": request,
            "lorry": {
                "id": row[0],
                "number": row[1],
                "driver": row[2],
                "mobile": row[3]
            }
        }
    )

@router.post("/lorries/edit/{lorry_id}")
def update_lorry(
    request: Request,
    lorry_id: int,
    lorry_number: str = Form(...),
    driver_name: str = Form(...),
    driver_mobile: str = Form(...)

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE LORRIES
        SET
            LORRY_NUMBER = :1,
            DRIVER_NAME = :2,
            DRIVER_MOBILE = :3
        WHERE LORRY_ID = :4
    """,
    (
        lorry_number,
        driver_name,
        driver_mobile,
        lorry_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/lorries",
        status_code=303
    )

@router.get("/lorries/delete/{lorry_id}")
def delete_lorry(request: Request, lorry_id: int):

    auth = check_login(request)
    if auth:
        return auth
    
    admin = require_admin(request)
    if admin:
        return admin


    conn = get_connection()
    cursor = conn.cursor()



    cursor.execute(
        "DELETE FROM LORRIES WHERE LORRY_ID = :1",
        (lorry_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/lorries",
        status_code=303
    )
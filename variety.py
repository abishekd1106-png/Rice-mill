from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from database import get_connection
from services.auth import check_login
from services.role import require_admin

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# -------------------------
# List Varieties
# -------------------------

@router.get("/varieties", response_class=HTMLResponse)
def varieties(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            VARIETY_ID,
            VARIETY_NAME,
            PRICE_PER_KG
        FROM VARIETIES
        ORDER BY VARIETY_ID
    """)

    rows = cursor.fetchall()

    variety_list = []

    for row in rows:

        variety_list.append({

            "id": row[0],
            "name": row[1],
            "price": row[2]

        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="varieties.html",
        context={
            "request": request,
            "varieties": variety_list
        }
    )


# -------------------------
# Add Variety Page
# -------------------------

@router.get("/varieties/add", response_class=HTMLResponse)
def add_variety(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    return templates.TemplateResponse(
        request=request,
        name="add_variety.html",
        context={
            "request": request
        }
    )


# -------------------------
# Save Variety
# -------------------------

@router.post("/varieties/add")
def save_variety(
    request: Request,
    variety_name: str = Form(...)
):
    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Check whether variety already exists
    cursor.execute("""
        SELECT COUNT(*)
        FROM VARIETIES
        WHERE UPPER(VARIETY_NAME) = UPPER(:1)
    """, (variety_name.strip(),))

    count = cursor.fetchone()[0]

    if count > 0:
        cursor.close()
        conn.close()

        return templates.TemplateResponse(
            request=request,
            name="add_variety.html",
            context={
                "request": request,
                "error": f'Variety "{variety_name}" already exists. Please enter a different variety name.',
                "variety_name": variety_name
            }
        )

    # Insert new variety
    cursor.execute("""
        INSERT INTO VARIETIES
        (
            VARIETY_NAME
        )
        VALUES
        (
            :1
        )
    """, (variety_name.strip(),))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/varieties",
        status_code=303
    )# -------------------------
# Edit Variety Page
# -------------------------

@router.get("/varieties/edit/{variety_id}", response_class=HTMLResponse)
def edit_variety(
    request: Request,
    variety_id: int
):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            VARIETY_ID,
            VARIETY_NAME,
            PRICE_PER_KG
        FROM VARIETIES
        WHERE VARIETY_ID = :1
    """, (variety_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if not row:
        return RedirectResponse(
            url="/varieties",
            status_code=303
        )

    return templates.TemplateResponse(
        request=request,
        name="edit_variety.html",
        context={
            "request": request,
            "variety": {
                "id": row[0],
                "name": row[1],
                "price": row[2]
            }
        }
    )


# -------------------------
# Update Variety
# -------------------------

@router.post("/varieties/edit/{variety_id}")
def update_variety(

    request: Request,

    variety_id: int,

    variety_name: str = Form(...),

    price_per_kg: float = Form(...)

):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE VARIETIES
        SET
            VARIETY_NAME = :1,
            PRICE_PER_KG = :2
        WHERE VARIETY_ID = :3
    """,
    (
        variety_name,
        price_per_kg,
        variety_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/varieties",
        status_code=303
    )


# -------------------------
# Delete Variety
# -------------------------

@router.get("/varieties/delete/{variety_id}")
def delete_variety(
    request: Request,
    variety_id: int
):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM VARIETIES WHERE VARIETY_ID = :1",
        (variety_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/varieties",
        status_code=303
    )
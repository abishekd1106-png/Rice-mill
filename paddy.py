from urllib import request
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form
from fastapi.responses import RedirectResponse
from services.role import require_admin
from services.auth import check_login

from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/paddy", response_class=HTMLResponse)
def paddy(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            P.PURCHASE_ID,
            TO_CHAR(P.PURCHASE_DATE,'DD-MM-YYYY'),
            C.CUSTOMER_NAME,
            L.LORRY_NUMBER,
            V.VARIETY_NAME,
            P.BAGS,
            P.NET_WEIGHT,
            P.TOTAL_AMOUNT

        FROM PADDY_PURCHASE P

        JOIN CUSTOMERS C
        ON P.CUSTOMER_ID = C.CUSTOMER_ID

        JOIN LORRIES L
        ON P.LORRY_ID = L.LORRY_ID

        JOIN VARIETIES V
        ON P.VARIETY_ID = V.VARIETY_ID

        ORDER BY P.PURCHASE_ID
    """)

    rows = cursor.fetchall()

    purchases = []

    for row in rows:

        purchases.append({

            "id": row[0],
            "date": row[1],
            "customer": row[2],
            "lorry": row[3],
            "variety": row[4],
            "bags": row[5],
            "weight": row[6],
            "amount": row[7]

        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="paddy.html",
        context={
            "request": request,
            "purchases": purchases
        }
    )



@router.get("/paddy/add", response_class=HTMLResponse)
def add_paddy(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()

    customer_cursor = conn.cursor()
    customer_cursor.execute("""
        SELECT CUSTOMER_ID, CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)
    customers = customer_cursor.fetchall()

    place_cursor = conn.cursor()
    place_cursor.execute("""
        SELECT PLACE_ID, PLACE_NAME
        FROM PLACES
        ORDER BY PLACE_NAME
    """)
    places = place_cursor.fetchall()

    lorry_cursor = conn.cursor()
    lorry_cursor.execute("""
        SELECT LORRY_ID, LORRY_NUMBER
        FROM LORRIES
        ORDER BY LORRY_NUMBER
    """)
    lorries = lorry_cursor.fetchall()

    variety_cursor = conn.cursor()
    variety_cursor.execute("""
        SELECT VARIETY_ID, VARIETY_NAME
        FROM VARIETIES
        ORDER BY VARIETY_NAME
    """)
    varieties = variety_cursor.fetchall()

    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="add_paddy.html",
        context={
            "request": request,
            "customers": customers,
            "places": places,
            "lorries": lorries,
            "varieties": varieties
        }
    )

@router.post("/paddy/add")
def save_paddy( request: Request,

    purchase_date: str = Form(...),
    customer_id: int = Form(...),
    place_id: int = Form(...),
    lorry_id: int = Form(...),
    variety_id: int = Form(...),
    bags: int = Form(...),
    gross_weight: float = Form(...),
    tare_weight: float = Form(...),
    net_weight: float = Form(...),
    rate_per_kg: float = Form(...),
    total_amount: float = Form(...),
    remarks: str = Form("")

):
    auth = check_login(request)
    if auth:
        return auth


    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO PADDY_PURCHASE
        (
            PURCHASE_DATE,
            CUSTOMER_ID,
            PLACE_ID,
            LORRY_ID,
            VARIETY_ID,
            BAGS,
            GROSS_WEIGHT,
            TARE_WEIGHT,
            NET_WEIGHT,
            RATE_PER_KG,
            TOTAL_AMOUNT,
            REMARKS
        )

        VALUES
        (
            TO_DATE(:1,'YYYY-MM-DD'),
            :2,
            :3,
            :4,
            :5,
            :6,
            :7,
            :8,
            :9,
            :10,
            :11,
            :12
        )

    """,
    (
        purchase_date,
        customer_id,
        place_id,
        lorry_id,
        variety_id,
        bags,
        gross_weight,
        tare_weight,
        net_weight,
        rate_per_kg,
        total_amount,
        remarks
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/paddy",
        status_code=303
    )

@router.get("/paddy/edit/{purchase_id}", response_class=HTMLResponse)
def edit_paddy(request: Request, purchase_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            PURCHASE_ID,
            TO_CHAR(PURCHASE_DATE,'YYYY-MM-DD'),
            CUSTOMER_ID,
            PLACE_ID,
            LORRY_ID,
            VARIETY_ID,
            BAGS,
            GROSS_WEIGHT,
            TARE_WEIGHT,
            NET_WEIGHT,
            RATE_PER_KG,
            TOTAL_AMOUNT,
            REMARKS
        FROM PADDY_PURCHASE
        WHERE PURCHASE_ID = :1
    """, (purchase_id,))

    row = cursor.fetchone()

    customer_cursor = conn.cursor()
    customer_cursor.execute("""
        SELECT CUSTOMER_ID, CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)
    customers = customer_cursor.fetchall()

    place_cursor = conn.cursor()
    place_cursor.execute("""
        SELECT PLACE_ID, PLACE_NAME
        FROM PLACES
        ORDER BY PLACE_NAME
    """)
    places = place_cursor.fetchall()

    lorry_cursor = conn.cursor()
    lorry_cursor.execute("""
        SELECT LORRY_ID, LORRY_NUMBER
        FROM LORRIES
        ORDER BY LORRY_NUMBER
    """)
    lorries = lorry_cursor.fetchall()

    variety_cursor = conn.cursor()
    variety_cursor.execute("""
        SELECT VARIETY_ID, VARIETY_NAME
        FROM VARIETIES
        ORDER BY VARIETY_NAME
    """)
    varieties = variety_cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_paddy.html",
        context={
            "request": request,
            "purchase": {
                "id": row[0],
                "date": row[1],
                "customer_id": row[2],
                "place_id": row[3],
                "lorry_id": row[4],
                "variety_id": row[5],
                "bags": row[6],
                "gross": row[7],
                "tare": row[8],
                "net": row[9],
                "rate": row[10],
                "amount": row[11],
                "remarks": row[12]
            },
            "customers": customers,
            "places": places,
            "lorries": lorries,
            "varieties": varieties
        }
    )

@router.post("/paddy/edit/{purchase_id}")
def update_paddy( request: Request,

    purchase_id: int,
    purchase_date: str = Form(...),
    customer_id: int = Form(...),
    place_id: int = Form(...),
    lorry_id: int = Form(...),
    variety_id: int = Form(...),
    bags: int = Form(...),
    gross_weight: float = Form(...),
    tare_weight: float = Form(...),
    net_weight: float = Form(...),
    rate_per_kg: float = Form(...),
    total_amount: float = Form(...),
    remarks: str = Form("")

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE PADDY_PURCHASE
        SET
            PURCHASE_DATE = TO_DATE(:1,'YYYY-MM-DD'),
            CUSTOMER_ID = :2,
            PLACE_ID = :3,
            LORRY_ID = :4,
            VARIETY_ID = :5,
            BAGS = :6,
            GROSS_WEIGHT = :7,
            TARE_WEIGHT = :8,
            NET_WEIGHT = :9,
            RATE_PER_KG = :10,
            TOTAL_AMOUNT = :11,
            REMARKS = :12
        WHERE PURCHASE_ID = :13
    """,
    (
        purchase_date,
        customer_id,
        place_id,
        lorry_id,
        variety_id,
        bags,
        gross_weight,
        tare_weight,
        net_weight,
        rate_per_kg,
        total_amount,
        remarks,
        purchase_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/paddy",
        status_code=303
    )

@router.get("/paddy/delete/{purchase_id}")
def delete_paddy(request: Request, purchase_id: int):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM PADDY_PURCHASE
        WHERE PURCHASE_ID = :1
    """, (purchase_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/paddy",
        status_code=303
    )
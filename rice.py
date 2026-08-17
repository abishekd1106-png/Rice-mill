from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form
from fastapi.responses import RedirectResponse
from services.auth import check_login
from httpcore import request
from services.role import require_admin



from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/rice", response_class=HTMLResponse)
def rice(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        R.DEPOSIT_ID,
        TO_CHAR(R.DEPOSIT_DATE,'DD-MM-YYYY'),
        R.PURCHASE_ID,
        R.TOTAL_RICE_BAGS,
        R.TOTAL_RICE_WEIGHT,
        R.BROKEN_RICE,
        R.HUSK_WEIGHT,
        R.BRAN_WEIGHT

    FROM RICE_DEPOSIT R

    ORDER BY R.DEPOSIT_ID
""")

    rows = cursor.fetchall()

    deposits = []

    for row in rows:
        deposits.append({
            "id": row[0],
            "date": row[1],
            "purchase_id": row[2],
            "bags": row[3],
            "weight": row[4],
            "broken": row[5],
            "husk": row[6],
            "bran": row[7]
        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="rice.html",
        context={
            "request": request,
            "deposits": deposits
        }
    )

@router.get("/rice/add", response_class=HTMLResponse)
def add_rice(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            P.PURCHASE_ID,
            C.CUSTOMER_NAME

        FROM PADDY_PURCHASE P

        JOIN CUSTOMERS C
        ON P.CUSTOMER_ID = C.CUSTOMER_ID

        ORDER BY P.PURCHASE_ID
    """)

    purchases = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="add_rice.html",
        context={
            "request": request,
            "purchases": purchases
        }
    )




@router.post("/rice/add")
def save_rice( request: Request,

    deposit_date: str = Form(...),
    purchase_id: int = Form(...),
    total_rice_bags: int = Form(...),
    total_rice_weight: float = Form(...),
    broken_rice: float = Form(...),
    husk_weight: float = Form(...),
    bran_weight: float = Form(...),
    remarks: str = Form("")

):
    
    

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO RICE_DEPOSIT
        (
            PURCHASE_ID,
            DEPOSIT_DATE,
            TOTAL_RICE_BAGS,
            TOTAL_RICE_WEIGHT,
            BROKEN_RICE,
            HUSK_WEIGHT,
            BRAN_WEIGHT,
            REMARKS
        )

        VALUES
        (
            :1,
            TO_DATE(:2,'YYYY-MM-DD'),
            :3,
            :4,
            :5,
            :6,
            :7,
            :8
        )

    """,
    (
        purchase_id,
        deposit_date,
        total_rice_bags,
        total_rice_weight,
        broken_rice,
        husk_weight,
        bran_weight,
        remarks
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/rice",
        status_code=303
    )

@router.get("/rice/edit/{deposit_id}", response_class=HTMLResponse)
def edit_rice(request: Request, deposit_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            DEPOSIT_ID,
            TO_CHAR(DEPOSIT_DATE,'YYYY-MM-DD'),
            PURCHASE_ID,
            TOTAL_RICE_BAGS,
            TOTAL_RICE_WEIGHT,
            BROKEN_RICE,
            HUSK_WEIGHT,
            BRAN_WEIGHT,
            REMARKS
        FROM RICE_DEPOSIT
        WHERE DEPOSIT_ID = :1
    """, (deposit_id,))

    row = cursor.fetchone()

    purchase_cursor = conn.cursor()

    purchase_cursor.execute("""
        SELECT
            P.PURCHASE_ID,
            C.CUSTOMER_NAME
        FROM PADDY_PURCHASE P
        JOIN CUSTOMERS C
        ON P.CUSTOMER_ID = C.CUSTOMER_ID
        ORDER BY P.PURCHASE_ID
    """)

    purchases = purchase_cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_rice.html",
        context={
            "request": request,
            "deposit": {
                "id": row[0],
                "date": row[1],
                "purchase_id": row[2],
                "bags": row[3],
                "weight": row[4],
                "broken": row[5],
                "husk": row[6],
                "bran": row[7],
                "remarks": row[8]
            },
            "purchases": purchases
        }
    )

@router.post("/rice/edit/{deposit_id}")
def update_rice(

    request: Request,

    deposit_id: int,
    deposit_date: str = Form(...),
    purchase_id: int = Form(...),
    total_rice_bags: int = Form(...),
    total_rice_weight: float = Form(...),
    broken_rice: float = Form(...),
    husk_weight: float = Form(...),
    bran_weight: float = Form(...),
    remarks: str = Form("")

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        UPDATE RICE_DEPOSIT

        SET

            PURCHASE_ID=:1,
            DEPOSIT_DATE=TO_DATE(:2,'YYYY-MM-DD'),
            TOTAL_RICE_BAGS=:3,
            TOTAL_RICE_WEIGHT=:4,
            BROKEN_RICE=:5,
            HUSK_WEIGHT=:6,
            BRAN_WEIGHT=:7,
            REMARKS=:8

        WHERE DEPOSIT_ID=:9

    """,
    (
        purchase_id,
        deposit_date,
        total_rice_bags,
        total_rice_weight,
        broken_rice,
        husk_weight,
        bran_weight,
        remarks,
        deposit_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/rice",
        status_code=303
    )

@router.get("/rice/delete/{deposit_id}")
def delete_rice(request: Request, deposit_id: int):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        DELETE FROM RICE_DEPOSIT

        WHERE DEPOSIT_ID=:1

    """,
    (deposit_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/rice",
        status_code=303
    )
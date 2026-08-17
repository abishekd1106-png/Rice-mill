from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from httpcore import request
from services.auth import check_login
from services.role import require_admin


from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# ==========================
# Payment List
# ==========================

@router.get("/payments", response_class=HTMLResponse)
def payments(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            P.PAYMENT_ID,
            P.PAYMENT_DATE,
            C.CUSTOMER_NAME,
            P.AMOUNT,
            P.PAYMENT_TYPE,
            P.REMARKS
        FROM PAYMENTS P
        LEFT JOIN CUSTOMERS C
            ON P.CUSTOMER_ID = C.CUSTOMER_ID
        ORDER BY P.PAYMENT_ID
    """)

    rows = cursor.fetchall()

    payment_list = []

    for row in rows:

        payment_list.append({

            "id": row[0],
            "date": row[1],
            "customer": row[2],
            "amount": row[3],
            "type": row[4],
            "remarks": row[5]

        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="payments.html",
        context={
            "request": request,
            "payments": payment_list
        }
    )


# ==========================
# Add Payment Page
# ==========================

@router.get("/payments/add", response_class=HTMLResponse)
def add_payment(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT CUSTOMER_ID, CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)

    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="add_payment.html",
        context={
            "request": request,
            "customers": customers
        }
    )


# ==========================
# Save Payment
# ==========================

@router.post("/payments/add")
def save_payment(request: Request,

    payment_date: str = Form(...),
    customer_id: int = Form(...),
    amount: float = Form(...),
    payment_type: str = Form(...),
    remarks: str = Form(...)

):
    auth = check_login(request)
    if auth:
        return auth


    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        INSERT INTO PAYMENTS
        (
            PAYMENT_DATE,
            CUSTOMER_ID,
            AMOUNT,
            PAYMENT_TYPE,
            REMARKS
        )

        VALUES
        (
            TO_DATE(:1,'YYYY-MM-DD'),
            :2,
            :3,
            :4,
            :5
        )

    """,

    (

        payment_date,
        customer_id,
        amount,
        payment_type,
        remarks

    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/payments",
        status_code=303
    )

# ==========================
# Edit Payment Page
# ==========================

@router.get("/payments/edit/{payment_id}", response_class=HTMLResponse)
def edit_payment(request: Request, payment_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            PAYMENT_ID,
            PAYMENT_DATE,
            CUSTOMER_ID,
            AMOUNT,
            PAYMENT_TYPE,
            REMARKS
        FROM PAYMENTS
        WHERE PAYMENT_ID = :1
    """, (payment_id,))

    payment = cursor.fetchone()

    cursor.execute("""
        SELECT
            CUSTOMER_ID,
            CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)

    customers = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_payment.html",
        context={
            "request": request,
            "payment": payment,
            "customers": customers
        }
    )


# ==========================
# Update Payment
# ==========================

@router.post("/payments/edit/{payment_id}")
def update_payment(request: Request,

    payment_id: int,

    payment_date: str = Form(...),
    customer_id: int = Form(...),
    amount: float = Form(...),
    payment_type: str = Form(...),
    remarks: str = Form(...)

):
    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        UPDATE PAYMENTS

        SET

            PAYMENT_DATE = TO_DATE(:1,'YYYY-MM-DD'),
            CUSTOMER_ID = :2,
            AMOUNT = :3,
            PAYMENT_TYPE = :4,
            REMARKS = :5

        WHERE PAYMENT_ID = :6

    """,

    (

        payment_date,
        customer_id,
        amount,
        payment_type,
        remarks,
        payment_id

    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/payments",
        status_code=303
    )

# ==========================
# Delete Payment
# ==========================

@router.get("/payments/delete/{payment_id}")
def delete_payment(request: Request, payment_id: int):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM PAYMENTS
        WHERE PAYMENT_ID = :1
    """, (payment_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/payments",
        status_code=303
    )
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from database import get_connection
from services.auth import check_login

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):

    if "user_id" not in request.session:
        return RedirectResponse(
            url="/",
            status_code=303
        )

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Dashboard Counts

    cursor.execute("SELECT COUNT(*) FROM CUSTOMERS")
    customer_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM LORRIES")
    lorry_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM PADDY_PURCHASE")
    purchase_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM RICE_DEPOSIT")
    deposit_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM RICE_DISPATCH")
    dispatch_count = cursor.fetchone()[0]

    cursor.execute("SELECT NVL(SUM(AMOUNT),0) FROM PAYMENTS")
    payment_total = cursor.fetchone()[0]

    # Company Details

    # Company Details

    cursor.execute("""
        SELECT
        COMPANY_NAME,
        ADDRESS,
        MOBILE,
        EMAIL,
        WEBSITE,
        LOGO
    FROM COMPANY_SETTINGS
    WHERE COMPANY_ID = 1
""")

    row = cursor.fetchone()

    if row:

     company = {
        "name": row[0] or "Rice Mill ERP",
        "address": row[1] or "",
        "mobile": row[2] or "",
        "email": row[3] or "",
        "website": row[4] or "",
        "logo": row[5] or ""
    }

    else:

     company = {
        "name": "Rice Mill ERP",
        "address": "",
        "mobile": "",
        "email": "",
        "website": "",
        "logo": ""
    }

    # Recent Paddy Purchases

    cursor.execute("""
        SELECT
            TO_CHAR(P.PURCHASE_DATE,'DD-MM-YYYY'),
            C.CUSTOMER_NAME,
            V.VARIETY_NAME,
            P.BAGS,
            P.TOTAL_AMOUNT
        FROM PADDY_PURCHASE P
        JOIN CUSTOMERS C
            ON P.CUSTOMER_ID = C.CUSTOMER_ID
        JOIN VARIETIES V
            ON P.VARIETY_ID = V.VARIETY_ID
        ORDER BY P.PURCHASE_DATE DESC
    """)

    recent_purchases = cursor.fetchmany(5)

    # Recent Payments

    cursor.execute("""
        SELECT
            TO_CHAR(P.PAYMENT_DATE,'DD-MM-YYYY'),
            C.CUSTOMER_NAME,
            P.AMOUNT,
            P.PAYMENT_TYPE
        FROM PAYMENTS P
        JOIN CUSTOMERS C
            ON P.CUSTOMER_ID = C.CUSTOMER_ID
        ORDER BY P.PAYMENT_DATE DESC
    """)

    recent_payments = cursor.fetchmany(5)

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
    request=request,
    name="dashboard.html",
    context={
        "request": request,
        "company": company,
        "customer_count": customer_count,
        "lorry_count": lorry_count,
        "purchase_count": purchase_count,
        "deposit_count": deposit_count,
        "dispatch_count": dispatch_count,
        "payment_total": payment_total,
        "recent_purchases": recent_purchases,
        "recent_payments": recent_payments
    }
)
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from services.auth import check_login

from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/reports", response_class=HTMLResponse)
def reports(
    request: Request,
    report_type: str = "",
    from_date: str = "",
    to_date: str = ""
):
    
    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Customer Dropdown
    cursor.execute("""
        SELECT CUSTOMER_ID, CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)
    customers = cursor.fetchall()

    # Variety Dropdown
    cursor.execute("""
        SELECT VARIETY_ID, VARIETY_NAME
        FROM VARIETIES
        ORDER BY VARIETY_NAME
    """)
    varieties = cursor.fetchall()

    report_data = []

    # =========================
    # Paddy Purchase Report
    # =========================
    if report_type == "paddy" and from_date and to_date:

        cursor.execute("""
            SELECT
                TO_CHAR(P.PURCHASE_DATE,'DD-MM-YYYY'),
                C.CUSTOMER_NAME,
                V.VARIETY_NAME,
                P.BAGS,
                P.NET_WEIGHT,
                P.TOTAL_AMOUNT

            FROM PADDY_PURCHASE P

            JOIN CUSTOMERS C
              ON P.CUSTOMER_ID = C.CUSTOMER_ID

            JOIN VARIETIES V
              ON P.VARIETY_ID = V.VARIETY_ID

            WHERE P.PURCHASE_DATE BETWEEN
                  TO_DATE(:1,'YYYY-MM-DD')
              AND TO_DATE(:2,'YYYY-MM-DD')

            ORDER BY P.PURCHASE_DATE
        """, (from_date, to_date))

        report_data = cursor.fetchall()

    # =========================
    # Rice Deposit Report
    # =========================
    elif report_type == "deposit" and from_date and to_date:

        cursor.execute("""
            SELECT
                TO_CHAR(DEPOSIT_DATE,'DD-MM-YYYY'),
                TOTAL_RICE_BAGS,
                TOTAL_RICE_WEIGHT,
                BROKEN_RICE,
                HUSK_WEIGHT,
                BRAN_WEIGHT

            FROM RICE_DEPOSIT

            WHERE DEPOSIT_DATE BETWEEN
                  TO_DATE(:1,'YYYY-MM-DD')
              AND TO_DATE(:2,'YYYY-MM-DD')

            ORDER BY DEPOSIT_DATE
        """, (from_date, to_date))

        report_data = cursor.fetchall()

    # =========================
    # Rice Dispatch Report
    # =========================
    elif report_type == "dispatch" and from_date and to_date:

        cursor.execute("""
            SELECT
                TO_CHAR(DISPATCH_DATE,'DD-MM-YYYY'),
                CUSTOMER_NAME,
                VEHICLE_NUMBER,
                DISPATCH_BAGS,
                DISPATCH_WEIGHT,
                RATE_PER_KG,
                TOTAL_AMOUNT

            FROM RICE_DISPATCH

            WHERE DISPATCH_DATE BETWEEN
                  TO_DATE(:1,'YYYY-MM-DD')
              AND TO_DATE(:2,'YYYY-MM-DD')

            ORDER BY DISPATCH_DATE
        """, (from_date, to_date))

        report_data = cursor.fetchall()

    # =========================
    # Payment Report
    # =========================
    elif report_type == "payment" and from_date and to_date:

        cursor.execute("""
            SELECT
                TO_CHAR(P.PAYMENT_DATE,'DD-MM-YYYY'),
                C.CUSTOMER_NAME,
                P.AMOUNT,
                P.PAYMENT_TYPE,
                P.REMARKS

            FROM PAYMENTS P

            JOIN CUSTOMERS C
              ON P.CUSTOMER_ID = C.CUSTOMER_ID

            WHERE P.PAYMENT_DATE BETWEEN
                  TO_DATE(:1,'YYYY-MM-DD')
              AND TO_DATE(:2,'YYYY-MM-DD')

            ORDER BY P.PAYMENT_DATE
        """, (from_date, to_date))

        report_data = cursor.fetchall()

    # =========================
    # Customer Report
    # =========================
    elif report_type == "customer":

        cursor.execute("""
            SELECT
                CUSTOMER_ID,
                CUSTOMER_NAME,
                MOBILE_NO,
                VILLAGE,
                ADDRESS
            FROM CUSTOMERS
            ORDER BY CUSTOMER_NAME
        """)

        report_data = cursor.fetchall()

    # =========================
    # Stock Report
    # =========================
    elif report_type == "stock":

        cursor.execute("""
SELECT
    V.VARIETY_NAME,

    SUM(RD.TOTAL_RICE_BAGS) AS TOTAL_BAGS,

    SUM(RD.TOTAL_RICE_WEIGHT) AS TOTAL_WEIGHT,

    NVL((
        SELECT SUM(D.DISPATCH_WEIGHT)
        FROM RICE_DISPATCH D
        JOIN RICE_DEPOSIT R2
            ON D.RICE_DEPOSIT_ID = R2.DEPOSIT_ID
        JOIN PADDY_PURCHASE P2
            ON R2.PURCHASE_ID = P2.PURCHASE_ID
        WHERE P2.VARIETY_ID = PP.VARIETY_ID
    ),0) AS DISPATCHED_WEIGHT,

    SUM(RD.TOTAL_RICE_WEIGHT) -
    NVL((
        SELECT SUM(D.DISPATCH_WEIGHT)
        FROM RICE_DISPATCH D
        JOIN RICE_DEPOSIT R2
            ON D.RICE_DEPOSIT_ID = R2.DEPOSIT_ID
        JOIN PADDY_PURCHASE P2
            ON R2.PURCHASE_ID = P2.PURCHASE_ID
        WHERE P2.VARIETY_ID = PP.VARIETY_ID
    ),0) AS AVAILABLE_WEIGHT

FROM RICE_DEPOSIT RD

JOIN PADDY_PURCHASE PP
    ON RD.PURCHASE_ID = PP.PURCHASE_ID

JOIN VARIETIES V
    ON PP.VARIETY_ID = V.VARIETY_ID

GROUP BY
    V.VARIETY_NAME,
    PP.VARIETY_ID

ORDER BY
    V.VARIETY_NAME
""")
        report_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="reports.html",
        context={
            "request": request,
            "customers": customers,
            "varieties": varieties,
            "report_type": report_type,
            "from_date": from_date,
            "to_date": to_date,
            "report_data": report_data
        }
    )
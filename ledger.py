from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database import get_connection
from services.auth import check_login

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/ledger")
def ledger(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Customer List
    cursor.execute("""
        SELECT CUSTOMER_ID,
               CUSTOMER_NAME
        FROM CUSTOMERS
        ORDER BY CUSTOMER_NAME
    """)

    customers = cursor.fetchall()

    customer_id = request.query_params.get("customer_id")

    ledger = []

    if customer_id:

        cursor.execute("""

            SELECT
                PURCHASE_DATE,
                'Paddy Purchase' AS PARTICULAR,
                TOTAL_AMOUNT AS DEBIT,
                0 AS CREDIT
            FROM PADDY_PURCHASE
            WHERE CUSTOMER_ID = :1

            UNION ALL

            SELECT
                PAYMENT_DATE,
                'Payment',
                0,
                AMOUNT
            FROM PAYMENTS
            WHERE CUSTOMER_ID = :1

            ORDER BY 1

        """, [customer_id])

        rows = cursor.fetchall()

        balance = 0

        for row in rows:

            balance += (row[2] or 0)
            balance -= (row[3] or 0)

            ledger.append({
                "date": row[0],
                "particular": row[1],
                "debit": row[2],
                "credit": row[3],
                "balance": balance
            })

            

    total_debit = sum(item["debit"] or 0 for item in ledger)
    total_credit = sum(item["credit"] or 0 for item in ledger)
    closing_balance = total_debit - total_credit

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
    request=request,
    name="ledger.html",
    context={
        "request": request,
        "customers": customers,
        "ledger": ledger,
        "selected_customer": customer_id,
        "total_debit": total_debit,
        "total_credit": total_credit,
        "closing_balance": closing_balance
    }
)
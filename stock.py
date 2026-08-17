from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from services.auth import check_login
from services.role import require_admin


from database import get_connection

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/stock")
def stock(request: Request):

    auth = check_login(request)

    if auth:
        return auth


    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        SELECT

            V.VARIETY_NAME,

            NVL(SUM(RD.TOTAL_RICE_BAGS),0) TOTAL_BAGS,

            NVL(SUM(RD.TOTAL_RICE_WEIGHT),0) TOTAL_WEIGHT,

            NVL
            (
                (
                    SELECT SUM(RS.DISPATCH_WEIGHT)
                    FROM RICE_DISPATCH RS
                    WHERE RS.RICE_DEPOSIT_ID = RD.DEPOSIT_ID
                ),
                0
            ) DISPATCHED,

            NVL(SUM(RD.TOTAL_RICE_WEIGHT),0)

            -

            NVL
            (
                (
                    SELECT SUM(RS.DISPATCH_WEIGHT)
                    FROM RICE_DISPATCH RS
                    WHERE RS.RICE_DEPOSIT_ID = RD.DEPOSIT_ID
                ),
                0
            ) AVAILABLE

        FROM RICE_DEPOSIT RD

        JOIN PADDY_PURCHASE PP
        ON RD.PURCHASE_ID = PP.PURCHASE_ID

        JOIN VARIETIES V
        ON PP.VARIETY_ID = V.VARIETY_ID

        GROUP BY

            V.VARIETY_NAME,
            RD.DEPOSIT_ID

        ORDER BY
            V.VARIETY_NAME

    """)

    stock = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="stock.html",
        context={
            "request": request,
            "stock": stock
        }
    ) 
    
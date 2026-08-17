from fastapi import APIRouter
from fastapi.responses import FileResponse
from openpyxl import Workbook


from database import get_connection

import os

router = APIRouter()


@router.get("/export/excel")
def export_excel(
    report_type: str = "",
    from_date: str = "",
    to_date: str = ""
):

    conn = get_connection()
    cursor = conn.cursor()

    wb = Workbook()
    ws = wb.active
    ws.title = "Report"

    # ==========================
    # Paddy Purchase Report
    # ==========================

    if report_type == "paddy":

        ws.append([
            "Date",
            "Customer",
            "Variety",
            "Bags",
            "Net Weight",
            "Total Amount"
        ])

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

        for row in cursor.fetchall():
            ws.append(row)

    # ==========================
    # Rice Deposit Report
    # ==========================

    elif report_type == "deposit":

        ws.append([
            "Date",
            "Rice Bags",
            "Rice Weight",
            "Broken Rice",
            "Husk Weight",
            "Bran Weight"
        ])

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

        for row in cursor.fetchall():
            ws.append(row)

                # ==========================
    # Rice Dispatch Report
    # ==========================

    elif report_type == "dispatch":

        ws.append([
            "Date",
            "Customer",
            "Vehicle",
            "Bags",
            "Weight",
            "Rate/KG",
            "Total Amount"
        ])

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

        for row in cursor.fetchall():
            ws.append(row)

    # ==========================
    # Payment Report
    # ==========================

    elif report_type == "payment":

        ws.append([
            "Date",
            "Customer",
            "Amount",
            "Payment Type",
            "Remarks"
        ])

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

        for row in cursor.fetchall():
            ws.append(row)

    # ==========================
    # Customer Report
    # ==========================

    elif report_type == "customer":

        ws.append([
            "Customer ID",
            "Customer Name",
            "Mobile",
            "Village",
            "Address"
        ])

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

        for row in cursor.fetchall():
            ws.append(row)

    # ==========================
    # Stock Report
    # ==========================

    elif report_type == "stock":

        ws.append([
            "Variety",
            "Rice Bags",
            "Rice Weight",
            "Dispatched",
            "Available"
        ])

        cursor.execute("""
            SELECT
                V.VARIETY_NAME,
                NVL(SUM(RD.TOTAL_RICE_BAGS),0),
                NVL(SUM(RD.TOTAL_RICE_WEIGHT),0),
                NVL(
                    (
                        SELECT SUM(RS.DISPATCH_WEIGHT)
                        FROM RICE_DISPATCH RS
                        WHERE RS.RICE_DEPOSIT_ID = RD.DEPOSIT_ID
                    ),0
                ),
                NVL(SUM(RD.TOTAL_RICE_WEIGHT),0)
                -
                NVL(
                    (
                        SELECT SUM(RS.DISPATCH_WEIGHT)
                        FROM RICE_DISPATCH RS
                        WHERE RS.RICE_DEPOSIT_ID = RD.DEPOSIT_ID
                    ),0
                )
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

        for row in cursor.fetchall():
            ws.append(row)

                # ==========================
    # Save Excel File
    # ==========================

    cursor.close()
    conn.close()

    file_name = f"{report_type}_report.xlsx"

    wb.save(file_name)

    return FileResponse(
        path=file_name,
        filename=file_name,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
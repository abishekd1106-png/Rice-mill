
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form
from fastapi.responses import RedirectResponse
from services.role import require_admin
from services.role import require_admin
from fastapi.responses import FileResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os



from database import get_connection
from services.auth import check_login

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/dispatch", response_class=HTMLResponse)
def dispatch(request: Request):

    auth = check_login(request)

    if auth:
        return auth
    
    

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
    D.DISPATCH_ID,
    TO_CHAR(D.DISPATCH_DATE,'DD-MM-YYYY'),
    D.CUSTOMER_NAME,
    D.VEHICLE_NUMBER,
    D.RICE_DEPOSIT_ID,
    D.DISPATCH_BAGS,
    D.DISPATCH_WEIGHT,
    D.RATE_PER_KG,
    D.TOTAL_AMOUNT
FROM RICE_DISPATCH D
ORDER BY D.DISPATCH_ID
    """)
    rows = cursor.fetchall()

    dispatches = []

    for row in rows:

        dispatches.append({

    "id": row[0],
    "date": row[1],
    "customer": row[2],
    "vehicle": row[3],
    "deposit_id": row[4],
    "bags": row[5],
    "weight": row[6],
    "rate": row[7],
    "amount": row[8]

})
    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="dispatch.html",
        context={
            "request": request,
            "dispatches": dispatches
        }
    )




@router.get("/dispatch/add", response_class=HTMLResponse)
def add_dispatch(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            DEPOSIT_ID,
            PURCHASE_ID
        FROM RICE_DEPOSIT
        ORDER BY DEPOSIT_ID
    """)

    deposits = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="add_dispatch.html",
        context={
            "request": request,
            "deposits": deposits
        }
    )

@router.post("/dispatch/add")
def save_dispatch(request: Request,

    dispatch_date: str = Form(...),
    customer_name: str = Form(...),
    vehicle_number: str = Form(...),
    rice_deposit_id: int = Form(...),
    dispatch_bags: int = Form(...),
    dispatch_weight: float = Form(...),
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

        INSERT INTO RICE_DISPATCH
        (
            DISPATCH_DATE,
            CUSTOMER_NAME,
            VEHICLE_NUMBER,
            RICE_DEPOSIT_ID,
            DISPATCH_BAGS,
            DISPATCH_WEIGHT,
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
            :9
        )

    """,
    (
        dispatch_date,
        customer_name,
        vehicle_number,
        rice_deposit_id,
        dispatch_bags,
        dispatch_weight,
        rate_per_kg,
        total_amount,
        remarks
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/dispatch",
        status_code=303
    )

@router.get("/dispatch/edit/{dispatch_id}", response_class=HTMLResponse)
def edit_dispatch(request: Request, dispatch_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            DISPATCH_ID,
            TO_CHAR(DISPATCH_DATE,'YYYY-MM-DD'),
            CUSTOMER_NAME,
            VEHICLE_NUMBER,
            RICE_DEPOSIT_ID,
            DISPATCH_BAGS,
            DISPATCH_WEIGHT,
            RATE_PER_KG,
            TOTAL_AMOUNT,
            REMARKS
        FROM RICE_DISPATCH
        WHERE DISPATCH_ID=:1
    """, (dispatch_id,))

    row = cursor.fetchone()

    cursor.execute("""
        SELECT
            DEPOSIT_ID,
            PURCHASE_ID
        FROM RICE_DEPOSIT
        ORDER BY DEPOSIT_ID
    """)

    deposits = cursor.fetchall()

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="edit_dispatch.html",
        context={
            "request": request,
            "dispatch": {
                "id": row[0],
                "date": row[1],
                "customer": row[2],
                "vehicle": row[3],
                "deposit_id": row[4],
                "bags": row[5],
                "weight": row[6],
                "rate": row[7],
                "amount": row[8],
                "remarks": row[9]
            },
            "deposits": deposits
        }
    )

@router.post("/dispatch/edit/{dispatch_id}")
def update_dispatch( request: Request,

    dispatch_id: int,
    dispatch_date: str = Form(...),
    customer_name: str = Form(...),
    vehicle_number: str = Form(...),
    rice_deposit_id: int = Form(...),
    dispatch_bags: int = Form(...),
    dispatch_weight: float = Form(...),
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

        UPDATE RICE_DISPATCH

        SET
            DISPATCH_DATE = TO_DATE(:1,'YYYY-MM-DD'),
            CUSTOMER_NAME = :2,
            VEHICLE_NUMBER = :3,
            RICE_DEPOSIT_ID = :4,
            DISPATCH_BAGS = :5,
            DISPATCH_WEIGHT = :6,
            RATE_PER_KG = :7,
            TOTAL_AMOUNT = :8,
            REMARKS = :9

        WHERE DISPATCH_ID = :10

    """,
    (
        dispatch_date,
        customer_name,
        vehicle_number,
        rice_deposit_id,
        dispatch_bags,
        dispatch_weight,
        rate_per_kg,
        total_amount,
        remarks,
        dispatch_id
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/dispatch",
        status_code=303
    )

@router.get("/dispatch/delete/{dispatch_id}")
def delete_dispatch(request: Request, dispatch_id: int):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM RICE_DISPATCH
        WHERE DISPATCH_ID = :1
    """, (dispatch_id,))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/dispatch",
        status_code=303
    )

@router.get("/dispatch/invoice/{dispatch_id}")
def dispatch_invoice(request: Request, dispatch_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Company Details
    cursor.execute("""
        SELECT
            COMPANY_NAME,
            ADDRESS,
            MOBILE,
            EMAIL,
            LOGO
        FROM COMPANY_SETTINGS
        WHERE COMPANY_ID = 1
    """)

    row = cursor.fetchone()

    company = {
        "name": row[0] if row else "",
        "address": row[1] if row else "",
        "mobile": row[2] if row else "",
        "email": row[3] if row else "",
        "logo": row[4] if row else ""
    }

    # Dispatch Details
# Dispatch Details

    cursor.execute("""
    SELECT
        TO_CHAR(DISPATCH_DATE,'DD-MM-YYYY'),
        CUSTOMER_NAME,
        VEHICLE_NUMBER,
        RICE_DEPOSIT_ID,
        DISPATCH_BAGS,
        DISPATCH_WEIGHT,
        RATE_PER_KG,
        TOTAL_AMOUNT,
        REMARKS
    FROM RICE_DISPATCH
    WHERE DISPATCH_ID = :1
""", (dispatch_id,))

    row = cursor.fetchone()

    dispatch = {

    "date": row[0],
    "customer": row[1],
    "vehicle": row[2],
    "deposit_id": row[3],
    "bags": row[4],
    "weight": row[5],
    "rate": row[6],
    "amount": row[7],
    "remarks": row[8]

}
    dispatch["id"] = dispatch_id
    dispatch["invoice_no"] = f"INV-{dispatch_id:06d}"

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
    request=request,
    name="dispatch_invoice.html",
    context={
        "request": request,
        "company": company,
        "dispatch": dispatch
    }
)

@router.get("/dispatch/pdf/{dispatch_id}")
def download_dispatch_pdf(request: Request, dispatch_id: int):

    auth = check_login(request)
    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    # Company
    cursor.execute("""
        SELECT
            COMPANY_NAME,
            ADDRESS,
            MOBILE,
            EMAIL
        FROM COMPANY_SETTINGS
        WHERE COMPANY_ID = 1
    """)

    company = cursor.fetchone()

    # Dispatch
    cursor.execute("""
        SELECT
            TO_CHAR(DISPATCH_DATE,'DD-MM-YYYY'),
            CUSTOMER_NAME,
            VEHICLE_NUMBER,
            RICE_DEPOSIT_ID,
            DISPATCH_BAGS,
            DISPATCH_WEIGHT,
            RATE_PER_KG,
            TOTAL_AMOUNT,
            REMARKS
        FROM RICE_DISPATCH
        WHERE DISPATCH_ID=:1
    """, (dispatch_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    pdf_name = f"Dispatch_Invoice_{dispatch_id}.pdf"

    doc = SimpleDocTemplate(pdf_name)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph(f"<b>{company[0]}</b>", styles["Title"]))
    elements.append(Paragraph(company[1], styles["Normal"]))
    elements.append(Paragraph(company[2], styles["Normal"]))
    elements.append(Paragraph(company[3], styles["Normal"]))
    elements.append(Paragraph("<br/>", styles["Normal"]))

    table_data = [

        ["Invoice No", f"INV-{dispatch_id:06d}"],
        ["Date", row[0]],
        ["Customer", row[1]],
        ["Vehicle", row[2]],
        ["Deposit ID", row[3]],
        ["Bags", row[4]],
        ["Weight", row[5]],
        ["Rate", f"₹ {row[6]}"],
        ["Amount", f"₹ {row[7]}"],
        ["Remarks", row[8]]

    ]

    table = Table(table_data, colWidths=[2.5 * inch, 4 * inch])

    table.setStyle(TableStyle([
        ("GRID",(0,0),(-1,-1),1,colors.black),
        ("BACKGROUND",(0,0),(0,-1),colors.lightgrey),
        ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),
        ("BOTTOMPADDING",(0,0),(-1,-1),8)
    ]))

    elements.append(table)

    doc.build(elements)

    return FileResponse(
        pdf_name,
        media_type="application/pdf",
        filename=pdf_name
    )
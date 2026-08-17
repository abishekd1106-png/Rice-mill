from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates

from database import get_connection
from services.auth import check_login
from services.role import require_admin
from fastapi import UploadFile, File

import os
import shutil
import uuid

router = APIRouter()

templates = Jinja2Templates(directory="templates")


# -------------------------
# Company Settings Page
# -------------------------

@router.get("/company")
def company_page(request: Request):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            COMPANY_NAME,
            ADDRESS,
            MOBILE,
            EMAIL,
            WEBSITE,
            GST_NUMBER,
            BANK_NAME,
            ACCOUNT_NUMBER,
            IFSC_CODE,
            LOGO
        FROM COMPANY_SETTINGS
        WHERE COMPANY_ID = 1
    """)

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    company = {

    "company_name": row[0] or "",
    "address": row[1] or "",
    "mobile": row[2] or "",
    "email": row[3] or "",
    "website": row[4] or "",
    "gst": row[5] or "",
    "bank": row[6] or "",
    "account": row[7] or "",
    "ifsc": row[8] or "",
    "logo": row[9] or ""

}

    return templates.TemplateResponse(
    request=request,
    name="company.html",
    context={
        "request": request,
        "company": company
    }
)


# -------------------------
# Save Company
# -------------------------


@router.post("/company")
def save_company(

    request: Request,

    company_name: str = Form(...),
    address: str = Form(""),
    mobile: str = Form(""),
    email: str = Form(""),
    website: str = Form(""),
    gst: str = Form(""),
    bank: str = Form(""),
    account: str = Form(""),
    ifsc: str = Form(""),
    logo: UploadFile = File(None)

):

    auth = check_login(request)
    if auth:
        return auth

    admin = require_admin(request)
    if admin:
        return admin

    # -------------------------
    # Save Logo
    # -------------------------

    logo_name = None

    if logo and logo.filename:

        folder = "static/uploads/logo"

        os.makedirs(folder, exist_ok=True)

        extension = os.path.splitext(logo.filename)[1]

        logo_name = str(uuid.uuid4()) + extension

        file_path = os.path.join(folder, logo_name)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(logo.file, buffer)

    # -------------------------
    # Database
    # -------------------------

    conn = get_connection()
    cursor = conn.cursor()

    if logo_name:

        cursor.execute("""

            UPDATE COMPANY_SETTINGS

            SET
                COMPANY_NAME = :1,
                ADDRESS = :2,
                MOBILE = :3,
                EMAIL = :4,
                WEBSITE = :5,
                GST_NUMBER = :6,
                BANK_NAME = :7,
                ACCOUNT_NUMBER = :8,
                IFSC_CODE = :9,
                LOGO = :10

            WHERE COMPANY_ID = 1

        """,
        (
            company_name,
            address,
            mobile,
            email,
            website,
            gst,
            bank,
            account,
            ifsc,
            logo_name
        ))

    else:

        cursor.execute("""

            UPDATE COMPANY_SETTINGS

            SET
                COMPANY_NAME = :1,
                ADDRESS = :2,
                MOBILE = :3,
                EMAIL = :4,
                WEBSITE = :5,
                GST_NUMBER = :6,
                BANK_NAME = :7,
                ACCOUNT_NUMBER = :8,
                IFSC_CODE = :9

            WHERE COMPANY_ID = 1

        """,
        (
            company_name,
            address,
            mobile,
            email,
            website,
            gst,
            bank,
            account,
            ifsc
        ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/company",
        status_code=303
    )
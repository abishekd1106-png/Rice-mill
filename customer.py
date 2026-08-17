from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from services.role import require_admin

from database import get_connection
from services.auth import check_login

router = APIRouter()

templates = Jinja2Templates(directory="templates")

@router.get("/customers", response_class=HTMLResponse)
def customers(request: Request):

    auth = check_login(request)
    
    if auth:
        return auth
    
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT CUSTOMER_ID,
               CUSTOMER_NAME,
               MOBILE_NO,
               VILLAGE,
               ADDRESS
        FROM CUSTOMERS
        ORDER BY CUSTOMER_ID
    """)

    rows = cursor.fetchall()

    customer_list = []

    for row in rows:
        customer_list.append({
            "id": row[0],
            "name": row[1],
            "mobile": row[2],
            "village": row[3],
            "address": row[4]
        })

    cursor.close()
    conn.close()

    return templates.TemplateResponse(
        request=request,
        name="customers.html",
        context={
            "request": request,
            "customers": customer_list
        }
    )

@router.get("/customers/add", response_class=HTMLResponse)
def add_customer_page(request: Request):

    auth = check_login(request)

    if auth:
     return auth

    return templates.TemplateResponse(
        request=request,
        name="add_customer.html",
        context={"request": request}
    )

@router.post("/customers/add")
def save_customer(

    request: Request,

    customer_name: str = Form(...),
    mobile_no: str = Form(""),
    village: str = Form(""),
    address: str = Form("")

):
    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO CUSTOMERS
        (
            CUSTOMER_NAME,
            MOBILE_NO,
            VILLAGE,
            ADDRESS
        )
        VALUES
        (
            :1,
            :2,
            :3,
            :4
        )
    """, (
        customer_name,
        mobile_no,
        village,
        address
    ))

    conn.commit()
    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/customers",
        status_code=303
    )


@router.get("/customers/edit/{customer_id}", response_class=HTMLResponse)
def edit_customer_page(
    request: Request,
    customer_id: int
):
    auth = check_login(request)

    if auth:
        return auth

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            CUSTOMER_ID,
            CUSTOMER_NAME,
            MOBILE_NO,
            VILLAGE,
            ADDRESS
        FROM CUSTOMERS
        WHERE CUSTOMER_ID = :1
    """, (customer_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if not row:
        return RedirectResponse(
            url="/customers",
            status_code=303
        )

    customer = {
        "id": row[0],
        "name": row[1],
        "mobile": row[2],
        "village": row[3],
        "address": row[4]
    }

    return templates.TemplateResponse(
        request=request,
        name="edit_customer.html",
        context={
            "request": request,
            "customer": customer
        }
    )

@router.post("/customers/update/{customer_id}")
def update_customer(

    request: Request,

    customer_id:int,

    customer_name:str=Form(...),

    mobile_no:str=Form(""),

    village:str=Form(""),

    address:str=Form("")

): 
    
    auth = check_login(request)

    if auth:
     return auth

    conn=get_connection()

    cursor=conn.cursor()

    cursor.execute("""

    UPDATE CUSTOMERS

    SET

    CUSTOMER_NAME=:1,

    MOBILE_NO=:2,

    VILLAGE=:3,

    ADDRESS=:4

    WHERE CUSTOMER_ID=:5

    """,(

    customer_name,

    mobile_no,

    village,

    address,

    customer_id

    ))

    conn.commit()

    cursor.close()

    conn.close()

    return RedirectResponse(

        "/customers",

        status_code=303

    )

@router.get("/customers/delete/{customer_id}")
def delete_customer(
    request: Request,
    customer_id: int
):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM CUSTOMERS WHERE CUSTOMER_ID = :1",
        (customer_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/customers",
        status_code=303
    )
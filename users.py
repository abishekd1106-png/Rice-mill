from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database import get_connection
from services.auth import check_login
from services.role import require_admin
from fastapi import Form
from fastapi.responses import RedirectResponse
from services.password import hash_password 

router = APIRouter()

templates = Jinja2Templates(directory="templates")


@router.get("/users")
def users(request: Request):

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

            USER_ID,
            FULL_NAME,
            USERNAME,
            ROLE

        FROM USERS

        ORDER BY USER_ID

    """)

    rows = cursor.fetchall()

    user_list = []

    for row in rows:

        user_list.append({

            "id": row[0],

            "name": row[1],

            "username": row[2],

            "role": row[3]

        })

    cursor.close()

    conn.close()

    return templates.TemplateResponse(

        request=request,

        name="users.html",

        context={

            "request": request,

            "users": user_list

        }

    )

@router.get("/users/add")
def add_user_page(request: Request):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    return templates.TemplateResponse(
        request=request,
        name="add_user.html",
        context={
            "request": request
        }
    )


@router.post("/users/add")
def save_user(

    request: Request,

    full_name: str = Form(...),

    username: str = Form(...),

    password: str = Form(...),

    role: str = Form(...)

):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    # Check duplicate username
    cursor.execute(
        "SELECT COUNT(*) FROM USERS WHERE USERNAME = :1",
        (username,)
    )

    count = cursor.fetchone()[0]

    if count > 0:

        cursor.close()
        conn.close()

        return templates.TemplateResponse(
            request=request,
            name="add_user.html",
            context={
                "request": request,
                "error": "Username already exists."
            }
        )

    # Hash password
    hashed_password = hash_password(password)

    # Insert new user
    cursor.execute("""

        INSERT INTO USERS
        (
            FULL_NAME,
            USERNAME,
            PASSWORD,
            ROLE
        )

        VALUES
        (
            :1,
            :2,
            :3,
            :4
        )

    """,
    (
        full_name,
        username,
        hashed_password,
        role
    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        url="/users",
        status_code=303
    )

@router.get("/users/edit/{user_id}")
def edit_user_page(
    request: Request,
    user_id: int
):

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
            USER_ID,
            FULL_NAME,
            USERNAME,
            ROLE

        FROM USERS

        WHERE USER_ID=:1

    """,(user_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    user = {

        "id": row[0],
        "full_name": row[1],
        "username": row[2],
        "role": row[3]

    }

    return templates.TemplateResponse(

        request=request,

        name="edit_user.html",

        context={

            "request": request,

            "user": user

        }

    )


@router.post("/users/update/{user_id}")
def update_user(

    request: Request,

    user_id: int,

    full_name: str = Form(...),

    username: str = Form(...),

    role: str = Form(...)

):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""

        UPDATE USERS

        SET

            FULL_NAME=:1,

            USERNAME=:2,

            ROLE=:3

        WHERE USER_ID=:4

    """,

    (

        full_name,

        username,

        role,

        user_id

    ))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(

        "/users",

        status_code=303

    )


@router.get("/users/password/{user_id}")
def change_password_page(
    request: Request,
    user_id: int
):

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
            USER_ID,
            FULL_NAME,
            USERNAME
        FROM USERS
        WHERE USER_ID=:1
    """, (user_id,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if not row:
        return RedirectResponse("/users", status_code=303)

    return templates.TemplateResponse(
        request=request,
        name="change_password.html",
        context={
            "request": request,
            "user": {
                "id": row[0],
                "full_name": row[1],
                "username": row[2]
            }
        }
    )


@router.post("/users/password/{user_id}")
def update_password(
    request: Request,
    user_id: int,
    password: str = Form(...)
):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    hashed_password = hash_password(password)

    cursor.execute("""
        UPDATE USERS
        SET PASSWORD=:1
        WHERE USER_ID=:2
    """, (hashed_password, user_id))

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        "/users",
        status_code=303
    )

@router.get("/users/delete/{user_id}")
def delete_user(
    request: Request,
    user_id: int
):

    auth = check_login(request)

    if auth:
        return auth

    admin = require_admin(request)

    if admin:
        return admin

    conn = get_connection()
    cursor = conn.cursor()

    # Don't delete yourself
    if request.session["user_id"] == user_id:

        cursor.close()
        conn.close()

        return templates.TemplateResponse(
            request=request,
            name="users.html",
            context={
                "request": request,
                "users": [],
                "error": "You cannot delete your own account."
            }
        )

    # Check whether the user is an ADMIN
    cursor.execute(
        "SELECT ROLE FROM USERS WHERE USER_ID=:1",
        (user_id,)
    )

    row = cursor.fetchone()

    if row and row[0] == "ADMIN":

        cursor.execute(
            "SELECT COUNT(*) FROM USERS WHERE ROLE='ADMIN'"
        )

        admin_count = cursor.fetchone()[0]

        if admin_count <= 1:

            cursor.close()
            conn.close()

            return templates.TemplateResponse(
                request=request,
                name="users.html",
                context={
                    "request": request,
                    "users": [],
                    "error": "Cannot delete the last ADMIN user."
                }
            )

    cursor.execute(
        "DELETE FROM USERS WHERE USER_ID=:1",
        (user_id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return RedirectResponse(
        "/users",
        status_code=303
    )
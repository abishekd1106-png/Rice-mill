from fastapi import Request
from fastapi.responses import HTMLResponse


def require_admin(request: Request):

    if request.session.get("role") != "ADMIN":

        return HTMLResponse(

            content="""
            <h2>Access Denied</h2>
            <p>You don't have permission to access this page.</p>
            <a href="/dashboard">Back to Dashboard</a>
            """,

            status_code=403

        )

    return None
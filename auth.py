from fastapi import Request
from fastapi.responses import RedirectResponse


def check_login(request: Request):

    if "user_id" not in request.session:

        return RedirectResponse(
            url="/",
            status_code=303
        )

    return None
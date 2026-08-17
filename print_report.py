from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()


@router.get("/print", response_class=HTMLResponse)
def print_report(
    report_type: str = "",
    from_date: str = "",
    to_date: str = ""
):
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Print Report</title>

        <style>

            body {{
                font-family: Arial, sans-serif;
                margin:40px;
            }}

            h1 {{
                text-align:center;
            }}

            table {{
                width:100%;
                border-collapse:collapse;
                margin-top:20px;
            }}

            th,
            td {{
                border:1px solid #000;
                padding:8px;
                text-align:left;
            }}

            th {{
                background:#f2f2f2;
            }}

            @media print {{
                button {{
                    display:none;
                }}
            }}

        </style>

    </head>

    <body>

        <h1>Rice Mill ERP</h1>

        <h2>{report_type.upper()} REPORT</h2>

        <p>
            From :
            {from_date}
            &nbsp;&nbsp;&nbsp;
            To :
            {to_date}
        </p>

        <hr>

        <p>
            Report generated successfully.
        </p>

        <button onclick="window.print()">
            Print
        </button>

    </body>
    </html>
    """
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_pending_balance(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

            SELECT
                c.CUSTOMER_NAME,

                NVL(p.total_purchase,0),

                NVL(pay.total_payment,0),

                NVL(p.total_purchase,0)-NVL(pay.total_payment,0) balance

            FROM CUSTOMERS c

            LEFT JOIN (

                SELECT
                    CUSTOMER_ID,
                    SUM(TOTAL_AMOUNT) total_purchase
                FROM PADDY_PURCHASE
                GROUP BY CUSTOMER_ID

            ) p

            ON c.CUSTOMER_ID=p.CUSTOMER_ID

            LEFT JOIN (

                SELECT
                    CUSTOMER_ID,
                    SUM(AMOUNT) total_payment
                FROM PAYMENTS
                GROUP BY CUSTOMER_ID

            ) pay

            ON c.CUSTOMER_ID=pay.CUSTOMER_ID

            WHERE NVL(p.total_purchase,0)-NVL(pay.total_payment,0) > 0

            ORDER BY balance DESC

        """)

        rows = cursor.fetchall()

        history = []

        total_pending = 0

        for row in rows:

            history.append({

                "customer": row[0],
                "purchase": row[1] or 0,
                "payment": row[2] or 0,
                "balance": row[3] or 0

            })

            total_pending += row[3] or 0

        return {

            "type": "pending_balance",

            "history": history,

            "total_customers": len(history),

            "total_pending": total_pending,

            "speech_en":
                f"There are {len(history)} customers with pending balances totaling {total_pending} rupees. {FOLLOWUP['en']}",

            "speech_ta":
                f"{len(history)} வாடிக்கையாளர்களுக்கு மொத்தம் {total_pending} ரூபாய் நிலுவை உள்ளது. {FOLLOWUP['ta']}"
        }

    finally:

        cursor.close()
        conn.close()
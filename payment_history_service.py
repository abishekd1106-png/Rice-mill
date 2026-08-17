from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_payment_history(customer_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT CUSTOMER_ID, CUSTOMER_NAME
            FROM CUSTOMERS
            WHERE LOWER(CUSTOMER_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [customer_name])

        customer = cursor.fetchone()

        if not customer:
            return {
                "type": "text",
                "language": language,
                "answer": "Customer not found."
            }

        customer_id = customer[0]
        customer_name = customer[1]

        cursor.execute("""
            SELECT
                PAYMENT_DATE,
                AMOUNT,
                PAYMENT_TYPE,
                REMARKS
            FROM PAYMENTS
            WHERE CUSTOMER_ID = :1
            ORDER BY PAYMENT_DATE DESC
        """, [customer_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No payment history found."
            }

        history = []
        total_amount = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "amount": row[1] or 0,
                "type": row[2] or "-",
                "remarks": row[3] or "-"
            })

            total_amount += row[1] or 0

        return {

            "type": "payment_history",

            "customer": customer_name,

            "history": history,

            "total_payments": len(history),
            "total_amount": total_amount,

            "speech_en":
                f"{customer_name} has made {len(history)} payments totaling {total_amount} rupees. {FOLLOWUP['en']}",

            "speech_ta":
                f"{customer_name} அவர்கள் {len(history)} முறை பணம் செலுத்தியுள்ளனர். மொத்த தொகை {total_amount} ரூபாய். {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
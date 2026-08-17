from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_customer_statement(customer_name, language):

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
                PURCHASE_DATE,
                'Purchase',
                PURCHASE_ID,
                TOTAL_AMOUNT
            FROM PADDY_PURCHASE
            WHERE CUSTOMER_ID = :1

            UNION ALL

            SELECT
                PAYMENT_DATE,
                'Payment',
                PAYMENT_ID,
                AMOUNT
            FROM PAYMENTS
            WHERE CUSTOMER_ID = :1

            ORDER BY 1

        """, [customer_id])

        rows = cursor.fetchall()

        statement = []

        total_purchase = 0
        total_payment = 0

        for row in rows:

            txn_type = row[1]
            amount = row[3] or 0

            statement.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "type": txn_type,
                "reference": f"{txn_type} #{row[2]}",
                "amount": amount
            })

            if txn_type == "Purchase":
                total_purchase += amount
            else:
                total_payment += amount

        balance = total_purchase - total_payment

        return {
            "type": "customer_statement",

            "customer": customer_name,

            "statement": statement,

            "total_purchase": total_purchase,
            "total_payment": total_payment,
            "balance": balance,

            "speech_en":
                f"{customer_name} has purchases worth {total_purchase} rupees, payments of {total_payment} rupees, and a balance of {balance} rupees. {FOLLOWUP['en']}",

            "speech_ta":
                f"{customer_name} அவர்களின் மொத்த கொள்முதல் {total_purchase} ரூபாய், செலுத்திய தொகை {total_payment} ரூபாய், நிலுவை {balance} ரூபாய். {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
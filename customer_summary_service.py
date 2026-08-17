from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_customer_summary(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            c.CUSTOMER_NAME,

            NVL(SUM(pp.TOTAL_AMOUNT),0) PURCHASE_AMOUNT,

            (
                SELECT NVL(SUM(p.AMOUNT),0)
                FROM PAYMENTS p
                WHERE p.CUSTOMER_ID=c.CUSTOMER_ID
            ) PAID_AMOUNT

        FROM CUSTOMERS c

        LEFT JOIN PADDY_PURCHASE pp
               ON c.CUSTOMER_ID=pp.CUSTOMER_ID

        GROUP BY
            c.CUSTOMER_ID,
            c.CUSTOMER_NAME

        ORDER BY PURCHASE_AMOUNT DESC

        """)

        rows = cursor.fetchall()

        customers = []

        for row in rows:

            purchase = float(row[1] or 0)
            payment = float(row[2] or 0)
            balance = purchase - payment

            customers.append({

                "customer": row[0],

                "purchase": purchase,

                "payment": payment,

                "balance": balance

            })

        return {

            "type": "customer_summary",

            "total_customers": len(customers),

            "customers": customers,

            "speech_en":
                f"There are {len(customers)} customers in the summary. {FOLLOWUP['en']}",

            "speech_ta":
                f"மொத்தம் {len(customers)} வாடிக்கையாளர்கள் உள்ளனர். {FOLLOWUP['ta']}"

        }

    finally:
        cursor.close()
        conn.close()
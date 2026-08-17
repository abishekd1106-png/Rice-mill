from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_customer_ledger(customer_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        # Find Customer
        cursor.execute("""
            SELECT CUSTOMER_ID, CUSTOMER_NAME
            FROM CUSTOMERS
            WHERE LOWER(CUSTOMER_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [customer_name])

        row = cursor.fetchone()

        if not row:
            return {
                "type":"text",
                "language":language,
                "answer":"Customer not found."
            }

        customer_id = row[0]
        customer_name = row[1]

        # Total Purchase
        cursor.execute("""
            SELECT NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE
            WHERE CUSTOMER_ID=:1
        """,[customer_id])

        purchase = cursor.fetchone()[0]

        # Total Payment
        cursor.execute("""
            SELECT NVL(SUM(AMOUNT),0)
            FROM PAYMENTS
            WHERE CUSTOMER_ID=:1
        """,[customer_id])

        payment = cursor.fetchone()[0]

        balance = purchase - payment

        return {

            "type":"customer_ledger",

            "customer":customer_name,

            "purchase":purchase,

            "payment":payment,

            "balance":balance,

            "speech_en":
                f"{customer_name}'s purchase amount is {purchase} rupees. "
                f"Payment received is {payment} rupees. "
                f"Pending balance is {balance} rupees. "
                f"{FOLLOWUP['en']}",

            "speech_ta":
                f"{customer_name} அவர்களின் மொத்த கொள்முதல் {purchase} ரூபாய். "
                f"செலுத்திய தொகை {payment} ரூபாய். "
                f"மீதம் {balance} ரூபாய். "
                f"{FOLLOWUP['ta']}"
        }

    finally:

        cursor.close()
        conn.close()
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_customer_count(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT COUNT(*) FROM CUSTOMERS")
        total = cursor.fetchone()[0]

        return {
            "type": "customer_count",
            "language": language,
            "total_customers": total,
            "speech_ta": f"மொத்தம் {total} வாடிக்கையாளர்கள் உள்ளனர். {FOLLOWUP['ta']}",
            "speech_en": f"We have {total} customers. {FOLLOWUP['en']}"
        }

    finally:
        cursor.close()
        conn.close()


def get_customer_purchase(customer, language):

    if not customer:
        return {
            "type": "text",
            "language": language,
            "answer": "Please tell me the customer name.",
            "speech_en": "Please tell me the customer name.",
            "speech_ta": "வாடிக்கையாளர் பெயரை சொல்லுங்கள்."
        }

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT CUSTOMER_NAME
            FROM CUSTOMERS
            WHERE LOWER(CUSTOMER_NAME)
            LIKE '%' || :1 || '%'
        """, [customer.lower()])

        row = cursor.fetchone()

        if not row:
            return {
                "type": "text",
                "language": language,
                "answer": "Customer not found.",
                "speech_ta": f"வாடிக்கையாளர் கிடைக்கவில்லை. {FOLLOWUP['ta']}",
                "speech_en": f"Customer not found. {FOLLOWUP['en']}"
            }

        cname = row[0]

        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(BAGS),0),
                NVL(SUM(NET_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE P
            JOIN CUSTOMERS C
            ON P.CUSTOMER_ID = C.CUSTOMER_ID
            WHERE LOWER(C.CUSTOMER_NAME)
            LIKE '%' || :1 || '%'
        """, [cname.lower()])

        purchases, bags, weight, amount = cursor.fetchone()

        return {
            "type": "customer_purchase",
            "language": language,
            "customer": cname,
            "purchases": purchases,
            "bags": bags,
            "weight": weight,
            "amount": amount,
            "speech_ta": f"{cname} அவர்கள் {purchases} முறை வாங்கியுள்ளார். மொத்தம் {bags} மூட்டைகள். மொத்த எடை {weight} கிலோ. மொத்த தொகை {amount:,} ரூபாய். {FOLLOWUP['ta']}",
            "speech_en": f"{cname} has made {purchases} purchases. Total bags {bags}. Total weight {weight} kilograms. Total amount {amount:,} rupees. {FOLLOWUP['en']}"
        }

    finally:
        cursor.close()
        conn.close()
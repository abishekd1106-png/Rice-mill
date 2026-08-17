from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def search_customer(customer_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                CUSTOMER_NAME,
                MOBILE_NO,
                VILLAGE,
                ADDRESS,
                CREATED_AT
            FROM CUSTOMERS
            WHERE LOWER(CUSTOMER_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [customer_name])

        row = cursor.fetchone()

        if not row:
            return {
                "type": "text",
                "language": language,
                "answer": "Customer not found."
            }

        return {
            "type": "customer_search",

            "customer": row[0],
            "mobile": row[1],
            "village": row[2],
            "address": row[3],
            "created_at": row[4].strftime("%d-%m-%Y") if row[4] else "",

            "speech_en":
                f"{row[0]} lives in {row[2]}. Mobile number is {row[1]}. {FOLLOWUP['en']}",

            "speech_ta":
                f"{row[0]} அவர்களின் ஊர் {row[2]}. மொபைல் எண் {row[1]}. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
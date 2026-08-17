from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_purchase_history(customer_name, language):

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
                p.PURCHASE_DATE,
                v.VARIETY_NAME,
                p.BAGS,
                p.NET_WEIGHT,
                p.RATE_PER_KG,
                p.TOTAL_AMOUNT
            FROM PADDY_PURCHASE p
            JOIN VARIETIES v
              ON p.VARIETY_ID = v.VARIETY_ID
            WHERE p.CUSTOMER_ID = :1
            ORDER BY p.PURCHASE_DATE DESC
        """, [customer_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No purchase history found."
            }

        history = []

        total_bags = 0
        total_weight = 0
        total_amount = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y"),
                "variety": row[1],
                "bags": row[2],
                "weight": row[3],
                "rate": row[4],
                "amount": row[5]
            })

            total_bags += row[2] or 0
            total_weight += row[3] or 0
            total_amount += row[5] or 0

        return {

            "type": "purchase_history",

            "customer": customer_name,

            "history": history,

            "total_purchase": len(history),
            "total_bags": total_bags,
            "total_weight": total_weight,
            "total_amount": total_amount,

            "speech_en":
                f"{customer_name} has {len(history)} purchases with a total amount of {total_amount} rupees. {FOLLOWUP['en']}",

            "speech_ta":
                f"{customer_name} அவர்கள் {len(history)} முறை கொள்முதல் செய்துள்ளனர். மொத்த தொகை {total_amount} ரூபாய். {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
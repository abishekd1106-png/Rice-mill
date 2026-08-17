from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_variety_history(variety_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT VARIETY_ID, VARIETY_NAME
            FROM VARIETIES
            WHERE LOWER(VARIETY_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [variety_name])

        variety = cursor.fetchone()

        if not variety:
            return {
                "type": "text",
                "language": language,
                "answer": "Variety not found."
            }

        variety_id = variety[0]
        variety_name = variety[1]

        cursor.execute("""
            SELECT
                p.PURCHASE_DATE,
                c.CUSTOMER_NAME,
                p.BAGS,
                p.NET_WEIGHT,
                p.RATE_PER_KG,
                p.TOTAL_AMOUNT
            FROM PADDY_PURCHASE p
            JOIN CUSTOMERS c
                ON p.CUSTOMER_ID = c.CUSTOMER_ID
            WHERE p.VARIETY_ID = :1
            ORDER BY p.PURCHASE_DATE DESC
        """, [variety_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No purchase history found for this variety."
            }

        history = []

        total_bags = 0
        total_weight = 0
        total_amount = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "customer": row[1],
                "bags": row[2] or 0,
                "weight": row[3] or 0,
                "rate": row[4] or 0,
                "amount": row[5] or 0
            })

            total_bags += row[2] or 0
            total_weight += row[3] or 0
            total_amount += row[5] or 0

        return {

            "type": "variety_history",

            "variety": variety_name,

            "history": history,

            "total_purchases": len(history),
            "total_bags": total_bags,
            "total_weight": total_weight,
            "total_amount": total_amount,

            "speech_en":
                f"{variety_name} has {len(history)} purchase entries with {total_bags} bags weighing {total_weight} kilograms. {FOLLOWUP['en']}",

            "speech_ta":
                f"{variety_name} ரகத்திற்கு {len(history)} கொள்முதல் பதிவுகள் உள்ளன. மொத்தம் {total_bags} மூட்டைகள் மற்றும் {total_weight} கிலோ எடை வாங்கப்பட்டுள்ளது. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
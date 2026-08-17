from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_lorry_history(lorry_number, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT LORRY_ID, LORRY_NUMBER
            FROM LORRIES
            WHERE LOWER(LORRY_NUMBER) LIKE '%' || LOWER(:1) || '%'
        """, [lorry_number])

        lorry = cursor.fetchone()

        if not lorry:
            return {
                "type": "text",
                "language": language,
                "answer": "Lorry not found."
            }

        lorry_id = lorry[0]
        lorry_number = lorry[1]

        cursor.execute("""
            SELECT
                p.PURCHASE_DATE,
                c.CUSTOMER_NAME,
                v.VARIETY_NAME,
                p.BAGS,
                p.NET_WEIGHT
            FROM PADDY_PURCHASE p
            JOIN CUSTOMERS c
                ON p.CUSTOMER_ID = c.CUSTOMER_ID
            JOIN VARIETIES v
                ON p.VARIETY_ID = v.VARIETY_ID
            WHERE p.LORRY_ID = :1
            ORDER BY p.PURCHASE_DATE DESC
        """, [lorry_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No lorry history found."
            }

        history = []

        total_bags = 0
        total_weight = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "customer": row[1],
                "variety": row[2],
                "bags": row[3] or 0,
                "weight": row[4] or 0
            })

            total_bags += row[3] or 0
            total_weight += row[4] or 0

        return {

            "type": "lorry_history",

            "lorry": lorry_number,

            "history": history,

            "total_trips": len(history),
            "total_bags": total_bags,
            "total_weight": total_weight,

            "speech_en":
                f"Lorry {lorry_number} completed {len(history)} trips carrying {total_bags} bags with a total weight of {total_weight} kilograms. {FOLLOWUP['en']}",

            "speech_ta":
                f"{lorry_number} லாரி {len(history)} பயணங்கள் செய்துள்ளது. மொத்தம் {total_bags} மூட்டைகள் மற்றும் {total_weight} கிலோ எடை கொண்டு சென்றுள்ளது. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
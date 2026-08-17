from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_place_history(place_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT PLACE_ID, PLACE_NAME
            FROM PLACES
            WHERE LOWER(PLACE_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [place_name])

        place = cursor.fetchone()

        if not place:
            return {
                "type": "text",
                "language": language,
                "answer": "Place not found."
            }

        place_id = place[0]
        place_name = place[1]

        cursor.execute("""
            SELECT
                p.PURCHASE_DATE,
                c.CUSTOMER_NAME,
                v.VARIETY_NAME,
                p.BAGS,
                p.NET_WEIGHT,
                p.TOTAL_AMOUNT
            FROM PADDY_PURCHASE p
            JOIN CUSTOMERS c
                ON p.CUSTOMER_ID = c.CUSTOMER_ID
            JOIN VARIETIES v
                ON p.VARIETY_ID = v.VARIETY_ID
            WHERE p.PLACE_ID = :1
            ORDER BY p.PURCHASE_DATE DESC
        """, [place_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No purchase history found for this place."
            }

        history = []

        total_bags = 0
        total_weight = 0
        total_amount = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "customer": row[1],
                "variety": row[2],
                "bags": row[3] or 0,
                "weight": row[4] or 0,
                "amount": row[5] or 0
            })

            total_bags += row[3] or 0
            total_weight += row[4] or 0
            total_amount += row[5] or 0

        return {

            "type": "place_history",

            "place": place_name,

            "history": history,

            "total_purchases": len(history),
            "total_bags": total_bags,
            "total_weight": total_weight,
            "total_amount": total_amount,

            "speech_en":
                f"{place_name} has {len(history)} purchase entries with {total_bags} bags and {total_weight} kilograms purchased. {FOLLOWUP['en']}",

            "speech_ta":
                f"{place_name} இடத்திலிருந்து {len(history)} கொள்முதல் பதிவுகள் உள்ளன. மொத்தம் {total_bags} மூட்டைகள் மற்றும் {total_weight} கிலோ வாங்கப்பட்டுள்ளது. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
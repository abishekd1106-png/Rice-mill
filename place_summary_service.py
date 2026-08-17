from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_place_summary(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            pl.PLACE_NAME,

            COUNT(pp.PURCHASE_ID),

            NVL(SUM(pp.BAGS),0),

            NVL(SUM(pp.NET_WEIGHT),0),

            NVL(SUM(pp.TOTAL_AMOUNT),0)

        FROM PLACES pl

        LEFT JOIN PADDY_PURCHASE pp
            ON pl.PLACE_ID = pp.PLACE_ID

        GROUP BY

            pl.PLACE_ID,
            pl.PLACE_NAME

        HAVING COUNT(pp.PURCHASE_ID) > 0

        ORDER BY

            SUM(pp.TOTAL_AMOUNT) DESC

        """)

        rows = cursor.fetchall()

        places = []

        for row in rows:

            places.append({

                "place": row[0],

                "purchase_count": int(row[1]),

                "bags": float(row[2] or 0),

                "weight": float(row[3] or 0),

                "amount": float(row[4] or 0)

            })

        return {

            "type": "place_summary",

            "total_places": len(places),

            "places": places,

            "speech_en":
                f"There are {len(places)} places in the report. {FOLLOWUP['en']}",

            "speech_ta":
                f"மொத்தம் {len(places)} இடங்கள் உள்ளன. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
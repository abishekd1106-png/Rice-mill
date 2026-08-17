from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_lorry_summary(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            l.LORRY_NUMBER,

            COUNT(pp.PURCHASE_ID),

            NVL(SUM(pp.BAGS),0),

            NVL(SUM(pp.NET_WEIGHT),0),

            NVL(SUM(pp.TOTAL_AMOUNT),0)

        FROM LORRIES l

        LEFT JOIN PADDY_PURCHASE pp
            ON l.LORRY_ID = pp.LORRY_ID

        GROUP BY

            l.LORRY_ID,
            l.LORRY_NUMBER

        HAVING COUNT(pp.PURCHASE_ID) > 0

        ORDER BY

            SUM(pp.TOTAL_AMOUNT) DESC

        """)

        rows = cursor.fetchall()

        lorries = []

        for row in rows:

            lorries.append({

                "lorry": row[0],

                "trip_count": int(row[1]),

                "bags": float(row[2] or 0),

                "weight": float(row[3] or 0),

                "amount": float(row[4] or 0)

            })

        return {

            "type": "lorry_summary",

            "total_lorries": len(lorries),

            "lorries": lorries,

            "speech_en":
                f"There are {len(lorries)} lorries in the report. {FOLLOWUP['en']}",

            "speech_ta":
                f"மொத்தம் {len(lorries)} லாரிகள் உள்ளன. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
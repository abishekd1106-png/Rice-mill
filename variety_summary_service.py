from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_variety_summary(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""

        SELECT

            v.VARIETY_NAME,

            COUNT(p.PURCHASE_ID),

            NVL(SUM(p.BAGS),0),

            NVL(SUM(p.NET_WEIGHT),0),

            NVL(SUM(p.TOTAL_AMOUNT),0)

        FROM VARIETIES v

        LEFT JOIN PADDY_PURCHASE p
            ON v.VARIETY_ID = p.VARIETY_ID

        GROUP BY

            v.VARIETY_ID,
            v.VARIETY_NAME

        HAVING COUNT(p.PURCHASE_ID) > 0
            

        ORDER BY
        
            SUM(p.TOTAL_AMOUNT) DESC NULLS LAST

        """)

        rows = cursor.fetchall()

        varieties = []

        for row in rows:

            varieties.append({

                "variety": row[0],

                "purchase_count": int(row[1]),

                "bags": float(row[2] or 0),

                "weight": float(row[3] or 0),

                "amount": float(row[4] or 0)

            })

        return {

            "type": "variety_summary",

            "total_varieties": len(varieties),

            "varieties": varieties,

            "speech_en":
                f"There are {len(varieties)} varieties in the report. {FOLLOWUP['en']}",

            "speech_ta":
                f"மொத்தம் {len(varieties)} வகைகள் உள்ளன. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
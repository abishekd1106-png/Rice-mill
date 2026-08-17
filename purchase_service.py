from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_today_purchase(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(BAGS),0),
                NVL(SUM(NET_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE
            WHERE TRUNC(PURCHASE_DATE)=TRUNC(SYSDATE)
        """)

        purchases, bags, weight, amount = cursor.fetchone()

        return {
            "type": "today_purchase",
            "language": language,
            "purchases": purchases,
            "bags": bags,
            "weight": weight,
            "amount": amount,
            "speech_ta": f"இன்று {purchases} கொள்முதல் பதிவுகள் உள்ளன. மொத்தம் {bags} மூட்டைகள். {weight} கிலோ. {amount:,} ரூபாய். {FOLLOWUP['ta']}",
            "speech_en": f"Today there are {purchases} purchase records. Total bags {bags}. Total weight {weight} kilograms. Total amount {amount:,} rupees. {FOLLOWUP['en']}"
        }

    finally:
        cursor.close()
        conn.close()
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_today_deposit(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
    SELECT
        COUNT(*),
        NVL(SUM(TOTAL_RICE_BAGS),0),
        NVL(SUM(TOTAL_RICE_WEIGHT),0)
    FROM RICE_DEPOSIT
    WHERE TRUNC(DEPOSIT_DATE)=TRUNC(SYSDATE)
    """)

        deposits, bags, weight = cursor.fetchone()

        return {
            "type": "today_deposit",
            "language": language,
            "deposits": deposits,
            "bags": bags,
            "weight": weight,
            "speech_ta":
                f"இன்று {deposits} டெபாசிட் பதிவுகள் உள்ளன. "
                f"{bags} மூட்டைகள். "
                f"மொத்தம் {weight} கிலோ. "
                f"{FOLLOWUP['ta']}",

            "speech_en":
                f"Today there are {deposits} rice deposits. "
                f"Total bags {bags}. "
                f"Total weight {weight} kilograms. "
                f"{FOLLOWUP['en']}"
        }

    finally:

        cursor.close()
        conn.close()
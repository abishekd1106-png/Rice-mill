from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_today_dispatch(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(DISPATCH_BAGS),0),
                NVL(SUM(DISPATCH_WEIGHT),0)
            FROM RICE_DISPATCH
            WHERE TRUNC(DISPATCH_DATE)=TRUNC(SYSDATE)
        """)

        dispatches, bags, weight = cursor.fetchone()

        return {
            "type": "today_dispatch",
            "language": language,
            "dispatches": dispatches,
            "bags": bags,
            "weight": weight,

            "speech_ta":
                f"இன்று {dispatches} டிஸ்பாச் பதிவுகள் உள்ளன. "
                f"{bags} மூட்டைகள். "
                f"மொத்தம் {weight} கிலோ அனுப்பப்பட்டுள்ளது. "
                f"{FOLLOWUP['ta']}",

            "speech_en":
                f"Today there are {dispatches} dispatch entries. "
                f"Total bags {bags}. "
                f"Total weight {weight} kilograms dispatched. "
                f"{FOLLOWUP['en']}"
        }

    finally:
        cursor.close()
        conn.close()
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}

def get_stock(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT NVL(SUM(TOTAL_RICE_WEIGHT),0)
            FROM RICE_DEPOSIT
        """)

        stock = cursor.fetchone()[0]

        return {
            "type": "stock",
            "language": language,
            "stock": stock,
            "speech_ta": f"தற்போது {stock} கிலோ அரிசி இருப்பு உள்ளது. {FOLLOWUP['ta']}",
            "speech_en": f"Currently {stock} kilograms of rice are available. {FOLLOWUP['en']}"
        }

    finally:

        cursor.close()
        conn.close()
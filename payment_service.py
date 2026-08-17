from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_today_payment(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(AMOUNT),0)
            FROM PAYMENTS
            WHERE TRUNC(PAYMENT_DATE)=TRUNC(SYSDATE)
        """)

        payments, amount = cursor.fetchone()

        return {
            "type": "today_payment",
            "language": language,
            "payments": payments,
            "amount": amount,
            "speech_ta": f"இன்று {payments} பணம் செலுத்தப்பட்ட பதிவுகள் உள்ளன. மொத்த தொகை {amount:,} ரூபாய். {FOLLOWUP['ta']}",
            "speech_en": f"Today there are {payments} payment records. Total payment amount is {amount:,} rupees. {FOLLOWUP['en']}"
        }

    except Exception as e:

        result = {
        "type": "today_payment",
        "language": language,
        "payments": payments,
        "amount": amount,
        "speech_ta": f"இன்று {payments} பணம் செலுத்தப்பட்ட பதிவுகள் உள்ளன. மொத்த தொகை {amount:,} ரூபாய். {FOLLOWUP['ta']}",
        "speech_en": f"Today there are {payments} payment records. Total payment amount is {amount:,} rupees. {FOLLOWUP['en']}"
    }

        print("Payment Response:", result)

        return result
    finally:

        cursor.close()
        conn.close()
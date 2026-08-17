from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_company_info(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT
                COMPANY_NAME,
                ADDRESS,
                MOBILE,
                EMAIL,
                GST_NUMBER
            FROM COMPANY_SETTINGS
            WHERE COMPANY_ID = 1
        """)

        row = cursor.fetchone()

        if not row:

            answer_ta = "Company விவரங்கள் இன்னும் Add ஆகல. Company Settings-ல போய் நிரப்புங்க."
            answer_en = "Company details are not set up yet. Please fill them in under Company Settings."

            answer = answer_ta if language == "ta" else answer_en

            return {
                "type": "text",
                "language": language,
                "answer": answer,
                "speech_ta": answer_ta,
                "speech_en": answer_en
            }

        name, address, mobile, email, gst = row

        speech_ta = (
            f"நிறுவனத்தின் பெயர் {name or '-'}. "
            f"முகவரி {address or '-'}. "
            f"தொடர்பு எண் {mobile or '-'}. "
            f"{FOLLOWUP['ta']}"
        )

        speech_en = (
            f"Company name is {name or '-'}. "
            f"Address: {address or '-'}. "
            f"Contact number: {mobile or '-'}. "
            f"{FOLLOWUP['en']}"
        )

        return {
            "type": "text",
            "language": language,
            "company_name": name,
            "address": address,
            "mobile": mobile,
            "email": email,
            "gst": gst,
            "answer": speech_ta if language == "ta" else speech_en,
            "speech_ta": speech_ta,
            "speech_en": speech_en
        }

    finally:

        cursor.close()
        conn.close()
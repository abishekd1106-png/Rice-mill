from database import get_connection
from datetime import datetime

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_date_transactions(date_value, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        if date_value.lower() == "today":
            report_date = datetime.today().strftime("%d-%m-%Y")
        else:
            report_date = date_value

        # Purchase
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(BAGS),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE
            WHERE TRUNC(PURCHASE_DATE)=TO_DATE(:1,'DD-MM-YYYY')
        """, [report_date])

        purchase = cursor.fetchone()

        # Payment
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(AMOUNT),0)
            FROM PAYMENTS
            WHERE TRUNC(PAYMENT_DATE)=TO_DATE(:1,'DD-MM-YYYY')
        """, [report_date])

        payment = cursor.fetchone()

        # Deposit
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(TOTAL_RICE_BAGS),0),
                NVL(SUM(TOTAL_RICE_WEIGHT),0)
            FROM RICE_DEPOSIT
            WHERE TRUNC(DEPOSIT_DATE)=TO_DATE(:1,'DD-MM-YYYY')
        """, [report_date])

        deposit = cursor.fetchone()

        # Dispatch
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(DISPATCH_BAGS),0),
                NVL(SUM(DISPATCH_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM RICE_DISPATCH
            WHERE TRUNC(DISPATCH_DATE)=TO_DATE(:1,'DD-MM-YYYY')
        """, [report_date])

        dispatch = cursor.fetchone()

        return {

            "type": "date_transactions",

            "date": report_date,

            "purchase_entries": purchase[0],
            "purchase_bags": purchase[1],
            "purchase_amount": purchase[2],

            "payment_entries": payment[0],
            "payment_amount": payment[1],

            "deposit_entries": deposit[0],
            "deposit_bags": deposit[1],
            "deposit_weight": deposit[2],

            "dispatch_entries": dispatch[0],
            "dispatch_bags": dispatch[1],
            "dispatch_weight": dispatch[2],
            "dispatch_amount": dispatch[3],

            "speech_en":
                f"Business report for {report_date} is ready. {FOLLOWUP['en']}",

            "speech_ta":
                f"{report_date} தேதிக்கான வணிக அறிக்கை தயாராக உள்ளது. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
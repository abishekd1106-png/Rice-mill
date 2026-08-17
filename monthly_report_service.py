from database import get_connection
from datetime import datetime

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_monthly_report(month_value, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        if month_value.lower() == "current":
            month_no = datetime.today().strftime("%m")
            month_name = datetime.today().strftime("%B %Y")
        else:
            dt = datetime.strptime(month_value, "%B")
            month_no = dt.strftime("%m")
            month_name = month_value

        # Purchase
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(BAGS),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE
            WHERE TO_CHAR(PURCHASE_DATE,'MM')=:1
        """, [month_no])

        purchase = cursor.fetchone()

        # Payment
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(AMOUNT),0)
            FROM PAYMENTS
            WHERE TO_CHAR(PAYMENT_DATE,'MM')=:1
        """, [month_no])

        payment = cursor.fetchone()

        # Deposit
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(TOTAL_RICE_BAGS),0),
                NVL(SUM(TOTAL_RICE_WEIGHT),0)
            FROM RICE_DEPOSIT
            WHERE TO_CHAR(DEPOSIT_DATE,'MM')=:1
        """, [month_no])

        deposit = cursor.fetchone()

        # Dispatch
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(DISPATCH_BAGS),0),
                NVL(SUM(DISPATCH_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM RICE_DISPATCH
            WHERE TO_CHAR(DISPATCH_DATE,'MM')=:1
        """, [month_no])

        dispatch = cursor.fetchone()

        return {

            "type": "monthly_report",

            "month": month_name,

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
                f"Monthly business report for {month_name} is ready. {FOLLOWUP['en']}",

            "speech_ta":
                f"{month_name} மாத வணிக அறிக்கை தயாராக உள்ளது. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
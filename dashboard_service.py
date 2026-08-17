from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_dashboard_summary(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        # Today's Purchase
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(BAGS),0),
                NVL(SUM(NET_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM PADDY_PURCHASE
            WHERE TRUNC(PURCHASE_DATE)=TRUNC(SYSDATE)
        """)

        purchase = cursor.fetchone()

        # Today's Deposit
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(TOTAL_RICE_BAGS),0),
                NVL(SUM(TOTAL_RICE_WEIGHT),0)
            FROM RICE_DEPOSIT
            WHERE TRUNC(DEPOSIT_DATE)=TRUNC(SYSDATE)
        """)

        deposit = cursor.fetchone()

        # Today's Dispatch
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(DISPATCH_BAGS),0),
                NVL(SUM(DISPATCH_WEIGHT),0),
                NVL(SUM(TOTAL_AMOUNT),0)
            FROM RICE_DISPATCH
            WHERE TRUNC(DISPATCH_DATE)=TRUNC(SYSDATE)
        """)

        dispatch = cursor.fetchone()

        # Today's Payment
        cursor.execute("""
            SELECT
                COUNT(*),
                NVL(SUM(AMOUNT),0)
            FROM PAYMENTS
            WHERE TRUNC(PAYMENT_DATE)=TRUNC(SYSDATE)
        """)

        payment = cursor.fetchone()

        # Customer Count    
        cursor.execute("""
            SELECT COUNT(*)
            FROM CUSTOMERS
        """)

        customers = cursor.fetchone()[0]

        insights = []

        if dispatch[2] < deposit[2]:
            insights.append("Dispatch is lower than deposited rice.")

        if purchase[0] == 0:
            insights.append("No purchases recorded today.")

        if payment[1] == 0:
            insights.append("No payments received today.")

        if not insights:
            insights.append("Business operations look normal today.")

        return {

            "type": "dashboard",

            "purchase_entries": purchase[0],
            "purchase_bags": purchase[1],
            "purchase_weight": purchase[2],
            "purchase_amount": purchase[3],

            "deposit_entries": deposit[0],
            "deposit_bags": deposit[1],
            "deposit_weight": deposit[2],

            "dispatch_entries": dispatch[0],
            "dispatch_bags": dispatch[1],
            "dispatch_weight": dispatch[2],
            "dispatch_amount": dispatch[3],

            "payment_entries": payment[0],
            "payment_amount": payment[1],

            "customers": customers,
            
            "insights": insights,

            "speech_en":
                f"Today's dashboard is ready. "
                f"Purchase entries {purchase[0]}, "
                f"Dispatch entries {dispatch[0]}, "
                f"Payments received {payment[1]} rupees. "
                f"{FOLLOWUP['en']}",

            "speech_ta":
                f"இன்றைய டாஷ்போர்டு தயாராக உள்ளது. "
                f"கொள்முதல் {purchase[0]}, "
                f"டிஸ்பாச் {dispatch[0]}, "
                f"பணம் {payment[1]} ரூபாய். "
                f"{FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_stock_report(language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        # Paddy Purchase
        cursor.execute("""
            SELECT
                NVL(SUM(BAGS),0),
                NVL(SUM(NET_WEIGHT),0)
            FROM PADDY_PURCHASE
        """)
        purchase = cursor.fetchone()

        # Rice Deposit
        cursor.execute("""
            SELECT
                NVL(SUM(TOTAL_RICE_BAGS),0),
                NVL(SUM(TOTAL_RICE_WEIGHT),0),
                NVL(SUM(BROKEN_RICE),0),
                NVL(SUM(HUSK_WEIGHT),0),
                NVL(SUM(BRAN_WEIGHT),0)
            FROM RICE_DEPOSIT
        """)
        deposit = cursor.fetchone()

        # Rice Dispatch
        cursor.execute("""
            SELECT
                NVL(SUM(DISPATCH_BAGS),0),
                NVL(SUM(DISPATCH_WEIGHT),0)
            FROM RICE_DISPATCH
        """)
        dispatch = cursor.fetchone()

        current_bags = (deposit[0] or 0) - (dispatch[0] or 0)
        current_weight = (deposit[1] or 0) - (dispatch[1] or 0)

        return {

            "type": "stock_report",

            "paddy_bags": purchase[0],
            "paddy_weight": purchase[1],

            "rice_bags": deposit[0],
            "rice_weight": deposit[1],

            "dispatch_bags": dispatch[0],
            "dispatch_weight": dispatch[1],

            "current_bags": current_bags,
            "current_weight": current_weight,

            "broken_rice": deposit[2],
            "husk": deposit[3],
            "bran": deposit[4],

            "speech_en":
                f"Current rice stock is {current_bags} bags weighing {current_weight} kilograms. {FOLLOWUP['en']}",

            "speech_ta":
                f"தற்போதைய அரிசி இருப்பு {current_bags} மூட்டைகள் மற்றும் {current_weight} கிலோ. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
from database import get_connection

FOLLOWUP = {
    "ta": "வேறு ஏதாவது தகவல் வேண்டுமா?",
    "en": "What else would you like to know?"
}


def get_deposit_history(customer_name, language):

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute("""
            SELECT CUSTOMER_ID, CUSTOMER_NAME
            FROM CUSTOMERS
            WHERE LOWER(CUSTOMER_NAME) LIKE '%' || LOWER(:1) || '%'
        """, [customer_name])

        customer = cursor.fetchone()

        if not customer:
            return {
                "type": "text",
                "language": language,
                "answer": "Customer not found."
            }

        customer_id = customer[0]
        customer_name = customer[1]

        cursor.execute("""
            SELECT
                rd.DEPOSIT_DATE,
                rd.TOTAL_RICE_BAGS,
                rd.TOTAL_RICE_WEIGHT,
                rd.BROKEN_RICE,
                rd.HUSK_WEIGHT,
                rd.BRAN_WEIGHT
            FROM RICE_DEPOSIT rd
            JOIN PADDY_PURCHASE pp
                ON rd.PURCHASE_ID = pp.PURCHASE_ID
            WHERE pp.CUSTOMER_ID = :1
            ORDER BY rd.DEPOSIT_DATE DESC
        """, [customer_id])

        rows = cursor.fetchall()

        if not rows:
            return {
                "type": "text",
                "language": language,
                "answer": "No deposit history found."
            }

        history = []

        total_bags = 0
        total_weight = 0
        total_broken = 0
        total_husk = 0
        total_bran = 0

        for row in rows:

            history.append({
                "date": row[0].strftime("%d-%m-%Y") if row[0] else "",
                "bags": row[1] or 0,
                "weight": row[2] or 0,
                "broken": row[3] or 0,
                "husk": row[4] or 0,
                "bran": row[5] or 0
            })

            total_bags += row[1] or 0
            total_weight += row[2] or 0
            total_broken += row[3] or 0
            total_husk += row[4] or 0
            total_bran += row[5] or 0

        return {

            "type": "deposit_history",

            "customer": customer_name,

            "history": history,

            "total_deposits": len(history),
            "total_bags": total_bags,
            "total_weight": total_weight,
            "total_broken": total_broken,
            "total_husk": total_husk,
            "total_bran": total_bran,

            "speech_en":
                f"{customer_name} has {len(history)} rice deposits with a total weight of {total_weight} kilograms. {FOLLOWUP['en']}",

            "speech_ta":
                f"{customer_name} அவர்கள் {len(history)} அரிசி டெபாசிட் செய்துள்ளனர். மொத்த எடை {total_weight} கிலோ. {FOLLOWUP['ta']}"
        }

    finally:
        cursor.close()
        conn.close()
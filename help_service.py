FOLLOWUP = {
    "ta": "வேறு ஏதாவது தெரிஞ்சுக்கணுமா?",
    "en": "What else would you like to know?"
}

# ------------------------------------------------------------------
# Module-wise help content (Tamil + English)
# Keyed by topic. Each topic has a Tamil answer and an English answer.
# ------------------------------------------------------------------

HELP_TOPICS = {

    "customer": {
        "ta": "Customer Add பண்ண: Sidebar-ல Customers கிளிக் பண்ணுங்க, மேல வலது பக்கம் 'Add Customer' Button கிளிக் பண்ணுங்க. Name கட்டாயம் நிரப்பணும், Mobile, Village, Address optional. கடைசில 'Save Customer' கிளிக் பண்ணுங்க.",
        "en": "To add a customer: go to Customers in the sidebar, click 'Add Customer'. Name is required, Mobile/Village/Address are optional. Click 'Save Customer' to finish."
    },
    "lorry": {
        "ta": "Lorry Add பண்ண: Sidebar-ல Lorries கிளிக் பண்ணி, 'Add Lorry' Button கிளிக் பண்ணுங்க. Lorry Number, Driver Name, Driver Mobile மூணும் கட்டாயம். 'Save Lorry' கிளிக் பண்ணுங்க.",
        "en": "To add a lorry: go to Lorries, click 'Add Lorry'. Lorry Number, Driver Name and Driver Mobile are all required. Click 'Save Lorry'."
    },
    "variety": {
        "ta": "Variety Add பண்ண: Sidebar-ல Varieties கிளிக் பண்ணி, 'Add Variety' Button கிளிக் பண்ணுங்க. Variety Name மற்றும் Price Per Kg நிரப்பி 'Save Variety' கிளிக் பண்ணுங்க.",
        "en": "To add a variety: go to Varieties, click 'Add Variety'. Enter the Variety Name and Price Per Kg, then click 'Save Variety'."
    },
    "place": {
        "ta": "Place Add பண்ண: Sidebar-ல Places கிளிக் பண்ணி, 'Add Place' Button கிளிக் பண்ணுங்க. Place Name நிரப்பி 'Save' கிளிக் பண்ணுங்க.",
        "en": "To add a place: go to Places, click 'Add Place', enter the Place Name and click 'Save'."
    },
    "paddy": {
        "ta": "Paddy Purchase Add பண்ண முன்னாடி Customer, Lorry, Variety, Place ஏற்கனவே Add ஆகி இருக்கணும். Sidebar-ல Paddy Purchase கிளிக் பண்ணி 'Add Purchase' கிளிக் பண்ணுங்க. Date, Customer, Place, Lorry, Variety Dropdown-ல தேர்வு பண்ணுங்க, Bags, Gross Weight, Tare Weight, Rate Per Kg நிரப்புங்க — Net Weight மற்றும் Total Amount தானாகவே கணக்கிடும். 'Save Purchase' கிளிக் பண்ணுங்க.",
        "en": "Before adding a Paddy Purchase, Customer, Lorry, Variety and Place must already exist. Go to Paddy Purchase, click 'Add Purchase', select the dropdowns, fill Bags/Gross Weight/Tare Weight/Rate Per Kg — Net Weight and Total Amount are auto-calculated. Click 'Save Purchase'."
    },
    "rice_deposit": {
        "ta": "Rice Deposit Add பண்ண முன்னாடி ஒரு Paddy Purchase Add ஆகி இருக்கணும். Sidebar-ல Rice Deposit கிளிக் பண்ணி 'Add Rice Deposit' கிளிக் பண்ணுங்க. அந்த Purchase-ஐ Dropdown-ல தேர்வு பண்ணி, Rice Bags, Rice Weight, Broken Rice, Husk Weight, Bran Weight நிரப்பி 'Save Rice Deposit' கிளிக் பண்ணுங்க.",
        "en": "Before adding a Rice Deposit, a Paddy Purchase must already exist. Go to Rice Deposit, click 'Add Rice Deposit', select the purchase, fill Rice Bags/Weight/Broken Rice/Husk/Bran, then click 'Save Rice Deposit'."
    },
    "dispatch": {
        "ta": "Rice Dispatch Add பண்ண முன்னாடி ஒரு Rice Deposit Add ஆகி இருக்கணும். Sidebar-ல Rice Dispatch கிளிக் பண்ணி 'Add Dispatch' கிளிக் பண்ணுங்க. Customer Name, Vehicle Number, Rice Deposit Dropdown, Dispatch Bags, Weight, Rate Per Kg நிரப்புங்க — Total Amount தானாகவே கணக்கிடும். 'Save Dispatch' கிளிக் பண்ணுங்க.",
        "en": "Before adding a Dispatch, a Rice Deposit must already exist. Go to Rice Dispatch, click 'Add Dispatch', fill Customer Name, Vehicle Number, select the deposit, fill Bags/Weight/Rate Per Kg — Total Amount is auto-calculated. Click 'Save Dispatch'."
    },
    "payment": {
        "ta": "Payment Add பண்ண: Sidebar-ல Payments கிளிக் பண்ணி 'Add Payment' கிளிக் பண்ணுங்க. Date, Customer Dropdown, Amount, Payment Type (Cash/UPI/Bank Transfer/Cheque) தேர்வு பண்ணி 'Save Payment' கிளிக் பண்ணுங்க.",
        "en": "To add a payment: go to Payments, click 'Add Payment'. Select Date, Customer, enter Amount, choose Payment Type (Cash/UPI/Bank Transfer/Cheque), then click 'Save Payment'."
    },
    "stock": {
        "ta": "Stock Module-ல Add Button இல்ல — இது View-only. Sidebar-ல Stock கிளிக் பண்ணா ஒவ்வொரு Variety-க்கும் இருக்கிற இருப்பு அளவு தெரியும். Paddy Purchase, Rice Deposit, Dispatch மூலமா இது தானாகவே Update ஆகும்.",
        "en": "Stock has no Add button — it's view-only. Go to Stock in the sidebar to see the available quantity per variety. It updates automatically from Paddy Purchase, Rice Deposit and Dispatch entries."
    },
    "user": {
        "ta": "புதுசா User Add பண்ண: Sidebar-ல User Management கிளிக் பண்ணி 'Add New User' கிளிக் பண்ணுங்க. Full Name, Username, Password நிரப்பி, Role-ல ADMIN அல்லது OPERATOR தேர்வு பண்ணி 'Save User' கிளிக் பண்ணுங்க.",
        "en": "To add a new user: go to User Management, click 'Add New User'. Fill Full Name, Username, Password, choose Role (ADMIN or OPERATOR), then click 'Save User'."
    },
    "report": {
        "ta": "Report எடுக்க: Sidebar-ல Reports கிளிக் பண்ணி, Report Type (Paddy/Deposit/Dispatch/Payment/Customer/Stock) தேர்வு பண்ணுங்க. From Date, To Date தேர்வு பண்ணி 'Generate Report' கிளிக் பண்ணுங்க. கீழ Export PDF அல்லது Export Excel Button-மூலமா Download பண்ணலாம்.",
        "en": "To generate a report: go to Reports, choose a Report Type, select From/To Date, and click 'Generate Report'. Use the Export PDF or Export Excel buttons below to download it."
    },
    "ledger": {
        "ta": "Customer Ledger Module-ல Add Button இல்ல. Sidebar-ல Customer Ledger கிளிக் பண்ணி, Customer தேர்வு பண்ணி Search பண்ணுங்க — அவரோட Total Purchase, Total Payment, Balance எல்லாம் தெரியும்.",
        "en": "Customer Ledger has no Add button. Go to Customer Ledger, select a customer and click Search to see their Total Purchase, Total Payment and Balance."
    },
    "company": {
        "ta": "Company Settings Update பண்ண: Sidebar-ல Company Settings கிளிக் பண்ணுங்க. Company Name, Address, Mobile, Email, GST, Bank விவரங்கள், Logo எல்லாம் Update பண்ணி Save கிளிக் பண்ணுங்க.",
        "en": "To update company details: go to Company Settings, edit Company Name/Address/Mobile/Email/GST/Bank details/Logo, then click Save."
    },
    "dashboard": {
        "ta": "Dashboard-ல உங்க Business-இன் இன்றைய summary முழுசா தெரியும் — Customers, Lorries, Purchases, Deposits, Dispatch எண்ணிக்கை, மொத்த Payment. Sidebar-ல Dashboard கிளிக் பண்ணுங்க.",
        "en": "Dashboard shows today's overview of your business — customer/lorry/purchase/deposit/dispatch counts and total payments. Click Dashboard in the sidebar."
    },
}

# General menu shown when the topic can't be detected, or user just says "help"
MENU_TA = (
    "நான் உங்களுக்கு உதவ தயார். இதுல எதைப்பத்தி வேணும்னா கேளுங்க: "
    "Customer, Lorry, Variety, Place, Paddy Purchase, Rice Deposit, Rice Dispatch, "
    "Payment, Stock, Customer Ledger, User Management, Reports, Company Settings. "
    "உதாரணமா 'Customer எப்படி add பண்றது' அப்படி கேளுங்க."
)

MENU_EN = (
    "I'm ready to help. Ask me about any of these: Customer, Lorry, Variety, Place, "
    "Paddy Purchase, Rice Deposit, Rice Dispatch, Payment, Stock, Customer Ledger, "
    "User Management, Reports, or Company Settings — for example, "
    "'How do I add a customer'."
)

# Keywords (English / Tanglish / Tamil) mapped to topic key.
# Checked in order — first match wins.
TOPIC_KEYWORDS = [
    ("customer", ["customer", "வாடிக்கையாளர்", "கஸ்டமர்"]),
    ("lorry", ["lorry", "வாகனம்", "லாரி"]),
    ("variety", ["variety", "varieties", "நெல் வகை", "வகை"]),
    ("place", ["place", "ஊர்", "village", "கிராமம்"]),
    ("rice_deposit", ["rice deposit", "deposit", "டெபாசிட்", "அரைத்த"]),
    ("dispatch", ["dispatch", "அனுப்ப", "delivery"]),
    ("paddy", ["paddy", "purchase", "நெல் வாங்க", "கொள்முதல்"]),
    ("payment", ["payment", "பணம்", "paid", "pay"]),
    ("stock", ["stock", "ஸ்டாக்", "இருப்பு"]),
    ("ledger", ["ledger", "லெட்ஜர்", "balance", "பாக்கி"]),
    ("user", ["user", "யூசர்", "login user", "role"]),
    ("report", ["report", "அறிக்கை"]),
    ("company", ["company", "நிறுவனம்", "gst", "logo"]),
    ("dashboard", ["dashboard", "டாஷ்போர்டு", "summary", "சுருக்கம்"]),
]


def detect_help_topic(question: str):
    """Look at the raw question text and figure out which module the
    person is asking for help about. Returns a topic key or None."""

    q = (question or "").lower()

    for topic, keywords in TOPIC_KEYWORDS:
        for kw in keywords:
            if kw.lower() in q:
                return topic

    return None


def get_help_response(question, language, topic=None):
    """Main entry point called from ai_engine.py for the 'help' intent.

    'topic' comes directly from Groq's classification when available
    (most accurate). If Groq didn't return one, fall back to keyword
    matching on the raw question text.
    """

    if not topic or topic not in HELP_TOPICS:
        topic = detect_help_topic(question)

    if topic and topic in HELP_TOPICS:

        answer_ta = HELP_TOPICS[topic]["ta"] + " " + FOLLOWUP["ta"]
        answer_en = HELP_TOPICS[topic]["en"] + " " + FOLLOWUP["en"]

    else:

        answer_ta = MENU_TA
        answer_en = MENU_EN

    answer = answer_ta if language == "ta" else answer_en

    return {
        "type": "text",
        "language": language,
        "answer": answer,
        "speech_ta": answer_ta,
        "speech_en": answer_en
    }


def get_greeting_response(language):

    answer_ta = "வணக்கம் 🙏 நான் உங்க Rice Mill Assistant. Stock, Payment, Customer, Reports — எதைப்பத்தி வேணும்னாலும் கேளுங்க."
    answer_en = "Hello 🙏 I'm your Rice Mill Assistant. Ask me about Stock, Payments, Customers, Reports — anything about the mill."

    answer = answer_ta if language == "ta" else answer_en

    return {
        "type": "text",
        "language": language,
        "answer": answer,
        "speech_ta": answer_ta,
        "speech_en": answer_en
    }


def get_unknown_response(language):

    answer_ta = "மன்னிக்கணும், அது எனக்கு புரியல. 'Help' அப்படி Type பண்ணி என்ன கேட்கலாம்னு பாருங்க."
    answer_en = "Sorry, I didn't understand that. Type 'help' to see what you can ask me."

    answer = answer_ta if language == "ta" else answer_en

    return {
        "type": "text",
        "language": language,
        "answer": answer,
        "speech_ta": answer_ta,
        "speech_en": answer_en
    }


def get_missing_field_response(field_name_ta, field_name_en, language):
    """Used when the AI recognised the intent (e.g. purchase_history) but
    couldn't find the required entity (e.g. customer name) in the question."""

    answer_ta = f"தயவுசெய்து {field_name_ta} சொல்லுங்க."
    answer_en = f"Please tell me the {field_name_en}."

    answer = answer_ta if language == "ta" else answer_en

    return {
        "type": "text",
        "language": language,
        "answer": answer,
        "speech_ta": answer_ta,
        "speech_en": answer_en
    }
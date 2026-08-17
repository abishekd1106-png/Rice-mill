import re
from services.groq_ai import ask_groq
from services.customer_service import get_customer_count, get_customer_purchase
from services.purchase_service import get_today_purchase
from services.stock_service import get_stock
from services.payment_service import get_today_payment
from services.deposit_service import get_today_deposit
from services.dispatch_service import get_today_dispatch
from services.dashboard_service import get_dashboard_summary
from services.ledger_service import get_customer_ledger
from services.customer_search_service import search_customer
from services.purchase_history_service import get_purchase_history
from services.payment_history_service import get_payment_history
from services.deposit_history_service import get_deposit_history
from services.lorry_history_service import get_lorry_history
from services.variety_history_service import get_variety_history
from services.place_history_service import get_place_history
from services.customer_statement_service import get_customer_statement
from services.pending_balance_service import get_pending_balance
from services.date_transactions_service import get_date_transactions
from services.monthly_report_service import get_monthly_report
from services.stock_report_service import get_stock_report
from services.customer_summary_service import get_customer_summary
from services.variety_summary_service import get_variety_summary
from services.place_summary_service import get_place_summary
from services.lorry_summary_service import get_lorry_summary
from services.info import get_company_info
from services.help_service import (
    get_help_response,
    get_greeting_response,
    get_unknown_response,
    get_missing_field_response,
)


def detect_language(question):

    q = question.lower().strip()

    # Tamil Unicode characters
    if re.search(r'[\u0B80-\u0BFF]', q):
        return "ta"

    # Common Tanglish words
    tamil_keywords = [
        "evlo",
        "iruku",
        "irukka",
        "kaatu",
        "kaami",
        "venum",
        "vena",
        "enna",
        "enga",
        "epdi",
        "yaar",
        "ethana",
        "intha",
        "indha",
        "ipo",
        "eppo",
        "apdi",
        "bro",
        "motham",
        "ethu",
        "sollunga",
        "paaru",
        "balance",
        "stock",
    ]

    for word in tamil_keywords:
        if word in q:
            return "ta"

    return "en"

def response(result, language):

    if isinstance(result, dict):
        result["language"] = language

    return result

def process_question(question):

    language = detect_language(question)

    ai = ask_groq(question)

    print("AI Response:", ai)

    # Groq's LLM-based language detection understands Tamil / Tanglish
    # far better than the local keyword list above. Prefer it whenever
    # it's present, and only fall back to the local guess if Groq
    # didn't return one.
    language = ai.get("language", language)

    print("Final Language:", language)

    intent = ai.get("intent", "unknown")
    customer = ai.get("customer")
    lorry = ai.get("lorry")
    variety = ai.get("variety")
    place = ai.get("place")
    date = ai.get("date")
    month = ai.get("month")


    if intent == "greeting":
        return get_greeting_response(language)

    elif intent == "help":
        topic = ai.get("topic")
        return get_help_response(question, language, topic)

    elif intent == "dashboard":
        return response(get_dashboard_summary(language), language)

    elif intent == "lorry":
        return response(get_lorry_summary(language), language)

    elif intent == "variety":
        return response(get_variety_summary(language), language)

    elif intent == "place":
        return response(get_place_summary(language), language)

    elif intent == "company_info":
        return get_company_info(language)

    elif intent == "rice_deposit":
        return response(get_today_deposit(language), language)

    elif intent == "dispatch":
        return response(get_today_dispatch(language), language)

    elif intent == "stock":

        return response(get_stock(language), language)
    
    elif intent == "customer_count":
        return response(get_customer_count(language), language)
    
    elif intent in ["purchase", "customer_purchase"]:

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_customer_purchase(customer, language), language)

    elif intent == "today_purchase":
        return response(get_today_purchase(language), language)
    
    elif intent == "today_payment":
        print("Calling payment service...")
        return response(get_today_payment(language), language)

    elif intent == "today_deposit":
        return response(get_today_deposit(language), language)

    elif intent == "today_dispatch":
        return response(get_today_dispatch(language), language)

    elif intent == "business_summary":
        return response(get_dashboard_summary(language), language)

    elif intent == "customer_ledger":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_customer_ledger(customer, language), language)

    elif intent == "customer_search":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(search_customer(customer, language), language)

    elif intent == "purchase_history":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_purchase_history(customer, language), language)

    elif intent == "payment_history":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_payment_history(customer, language), language)

    elif intent == "deposit_history":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_deposit_history(customer, language), language)

    elif intent == "lorry_history":

        if not lorry:
            return get_missing_field_response("லாரி எண்ணை", "lorry number", language)

        return response(get_lorry_history(lorry, language), language)

    elif intent == "variety_history":

        if not variety:
            return get_missing_field_response("நெல் வகையை", "variety name", language)

        return response(get_variety_history(variety, language), language)

    elif intent == "place_history":

        place = ai.get("place")

        if not place:
            return get_missing_field_response("ஊர் பெயரை", "place name", language)

        return response(get_place_history(place, language), language)

    elif intent == "customer_statement":

        if not customer:
            return get_missing_field_response("வாடிக்கையாளர் பெயரை", "customer name", language)

        return response(get_customer_statement(customer, language), language)

    elif intent == "pending_balance":

        return response(get_pending_balance(language), language)

    elif intent == "date_transactions":

        if not date:
         date = "today"

        return response(get_date_transactions(date, language), language)

    elif intent == "monthly_report":

        if not month:
            month = "current"

        return response(get_monthly_report(month, language), language)

    elif intent == "stock_report":

        return response(get_stock_report(language), language)

    elif intent == "customer_summary":

        return response(get_customer_summary(language), language)

    elif intent == "variety_summary":

        return response(get_variety_summary(language), language)

    elif intent == "place_summary":

        return response(get_place_summary(language), language)

    elif intent == "lorry_summary":

        return response(get_lorry_summary(language), language)

    else:
        return get_unknown_response(language)
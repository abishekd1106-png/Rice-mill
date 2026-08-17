def detect_intent(question):

    question = question.lower()

    if any(word in question for word in [
        "stock", "rice stock", "available", "அரிசி", "ஸ்டாக்"
    ]):
        return "stock"

    elif any(word in question for word in [
        "purchase", "buy", "வாங்க"
    ]):
        return "purchase"

    elif any(word in question for word in [
        "payment", "paid", "cash", "பணம்"
    ]):
        return "payment"

    elif any(word in question for word in [
        "dispatch", "delivery", "அனுப்பு"
    ]):
        return "dispatch"

    elif any(word in question for word in [
        "customer", "customers", "வாடிக்கையாளர்"
    ]):
        return "customer"

    elif any(word in question for word in [
        "summary",
        "dashboard",
        "today",
        "today summary",
        "status",
        "இன்று",
        "சுருக்கம்"
    ]):
        return "dashboard"

    return "unknown"
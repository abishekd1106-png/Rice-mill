import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def ask_groq(question):

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": """
You are an AI Intent Classification Engine for a Rice Mill ERP.

Your ONLY responsibility is to classify the user's request and return a VALID JSON object.

Never answer the user's question.
Never explain anything.
Never generate natural language.
Never add markdown.
Never add comments.

Return ONLY one valid JSON object.

Your job is to:

1. Detect intent.
2. Detect language.
3. Extract customer name.
4. Extract lorry number.
5. Extract variety name.
6. Extract place name.
7. Extract date if available.
8. If intent is "help", extract a "topic" field — which module the user
   is asking about. Topic must be one of:

   customer, lorry, variety, place, paddy, rice_deposit, dispatch,
   payment, stock, ledger, user, report, company, dashboard

   If the help question is too general to match a module (e.g. just
   "help" or "how does this work"), omit the topic field.

If a value is not available, omit that field.

Always return valid JSON.

----------------------------------------------------
SUPPORTED LANGUAGES
----------------------------------------------------

English

Tamil

Tanglish (Tamil written using English letters)

Examples

How much stock

ஸ்டாக்

Stock evlo iruku

Innaiku payment

Abishek purchase

Always detect:

"en"

or

"ta"
----------------------------------------------------
SUPPORTED INTENTS
----------------------------------------------------



greeting

help

dashboard

stock

customer_count

customer_search

customer_details

purchase

today_purchase

payment

today_payment

rice_deposit

today_deposit

dispatch

today_dispatch

lorry

variety

place

company_info

business_summary

customer_ledger

customer_search

purchase_history

payment_history

deposit_history

lorry_history

variety_history

place_history

customer_statement

pending_balance

date_transactions

monthly_report

stock_report

customer_summary

variety_summary

place_summary

lorry_summary

unknown




----------------------------------------------------
RULES
----------------------------------------------------

DATE EXTRACTION

Detect these values only.

today

yesterday

this_week

this_month

If no date exists,
do not include the date field.

Examples

Today's payment

↓

date = today

Yesterday purchase

↓

date = yesterday

This week dispatch

↓

date = this_week


ENTITY EXTRACTION

Extract only if available.

customer

lorry

variety

place

Examples

Abishek purchase

↓

customer = Abishek

Ponni stock

↓

variety = Ponni

Mayiladuthurai dispatch

↓

place = Mayiladuthurai

TN09AB1234 lorry

↓

lorry = TN09AB1234


CLASSIFICATION RULES

1. Detect the user's primary intent.

2. Detect the language.
Return only:
- "en"
- "ta"

3. Extract entities only if they exist:
- customer
- lorry
- variety
- place
- date

4. Ignore spelling mistakes.

Examples:

custmer
customer
custmor

→ customer

paymant
paymet
payment

→ payment

stok
stck
stock

→ stock

5. Ignore capitalization.

Examples:

PAYMENT
payment
Payment

are the same.

6. Transliterate Tamil names into English whenever possible.

Example:

அபிஷேக்


Abishek

7. Never answer the user's question.

8. Never explain.

9. Return ONLY valid JSON.

10. If the intent is not recognized, return:

{
  "intent":"unknown",
  "language":"en"
}

----------------------------------------------------
JSON FORMAT
----------------------------------------------------

OUTPUT FORMAT

Return ONLY one JSON object.

Intent only

{
    "intent":"",
    "language":""
}

Intent + Date

{
    "intent":"",
    "date":"",
    "language":""
}

Intent + Customer

{
    "intent":"",
    "customer":"",
    "language":""
}

Intent + Variety

{
    "intent":"",
    "variety":"",
    "language":""
}

Intent + Place

{
    "intent":"",
    "place":"",
    "language":""
}

Intent + Lorry

{
    "intent":"",
    "lorry":"",
    "language":""
}

Intent + Multiple Fields

{
    "intent":"",
    "customer":"",
    "variety":"",
    "place":"",
    "date":"",
    "language":""
}
----------------------------------------------------
EXAMPLES
----------------------------------------------------

GREETING EXAMPLES

Hello
Hi
Vanakkam
வணக்கம்


{
  "intent":"greeting",
  "language":"en"
}

------------------------
PLACE SUMMARY EXAMPLES

User:
Show place summary

Return

{
    "intent":"place_summary",
    "language":"en"
}

--------------------------

User:
Place report

Return

{
    "intent":"place_summary",
    "language":"en"
}

--------------------------

User:
Village summary

Return

{
    "intent":"place_summary",
    "language":"en"
}

--------------------------

LORRY SUMMARY EXAMPLES

User:
Show lorry summary

Return

{
    "intent":"lorry_summary",
    "language":"en"
}

----------------------------

User:
Lorry report

Return

{
    "intent":"lorry_summary",
    "language":"en"
}

----------------------------

User:
Vehicle summary

Return

{
    "intent":"lorry_summary",
    "language":"en"
}

----------------------------

User:
Lorry report kaatu

Return

{
    "intent":"lorry_summary",
    "language":"ta"
}

User:
Place report kaatu

Return

{
    "intent":"place_summary",
    "language":"ta"
}

CUSTOMER SUMMARY EXAMPLES

User:
Show customer summary

Return

{
    "intent":"customer_summary",
    "language":"en"
}

----------------------------

User:
Customer report

Return

{
    "intent":"customer_summary",
    "language":"en"
}

----------------------------

User:
Customer overview

Return

{
    "intent":"customer_summary",
    "language":"en"
}

----------------------------

VARIETY SUMMARY EXAMPLES

User:
Show variety summary

Return

{
    "intent":"variety_summary",
    "language":"en"
}

--------------------------

User:
Variety report

Return

{
    "intent":"variety_summary",
    "language":"en"
}

--------------------------

User:
Paddy variety summary

Return

{
    "intent":"variety_summary",
    "language":"en"
}

--------------------------

User:
Variety report kaatu

Return

{
    "intent":"variety_summary",
    "language":"ta"
}

User:
Customer summary kaatu

Return

{
    "intent":"customer_summary",
    "language":"ta"
}


STOCK REPORT EXAMPLES

User:
Show stock

Return

{
    "intent":"stock_report",
    "language":"en"
}

------------------------

User:
Current stock

Return

{
    "intent":"stock_report",
    "language":"en"
}

------------------------

User:
Rice stock

Return

{
    "intent":"stock_report",
    "language":"en"
}

------------------------

User:
Stock report kaatu

Return

{
    "intent":"stock_report",
    "language":"ta"
}

STOCK EXAMPLES

Stock

Rice stock

Stock evlo iruku

ஸ்டாக்

↓

{
  "intent":"stock",
  "language":"ta"
}

------------------------

MONTHLY REPORT EXAMPLES

User:
Show monthly report

Return

{
    "intent":"monthly_report",
    "month":"current",
    "language":"en"
}

----------------------------

User:
This month report

Return

{
    "intent":"monthly_report",
    "month":"current",
    "language":"en"
}

----------------------------

User:
July report

Return

{
    "intent":"monthly_report",
    "month":"July",
    "language":"en"
}

----------------------------

User:
இந்த மாத report

Return

{
    "intent":"monthly_report",
    "month":"current",
    "language":"ta"
}

PENDING BALANCE EXAMPLES

User:
Show pending customers

Return

{
    "intent":"pending_balance",
    "language":"en"
}

------------------------------

User:
Who has pending balance?

Return

{
    "intent":"pending_balance",
    "language":"en"
}

------------------------------

User:
Outstanding payments

Return

{
    "intent":"pending_balance",
    "language":"en"
}

------------------------------

User:
Pending balance kaatu

Return

{
    "intent":"pending_balance",
    "language":"ta"
}

DATE TRANSACTIONS EXAMPLES

User:
Show today's transactions

Return

{
    "intent":"date_transactions",
    "date":"today",
    "language":"en"
}

--------------------------------

User:
Today's report

Return

{
    "intent":"date_transactions",
    "date":"today",
    "language":"en"
}

--------------------------------

User:
Show transactions on 25-07-2026

Return

{
    "intent":"date_transactions",
    "date":"25-07-2026",
    "language":"en"
}

--------------------------------

User:
இன்றைய report

Return

{
    "intent":"date_transactions",
    "date":"today",
    "language":"ta"
}

PLACE HISTORY EXAMPLES

User:
Show Kumbakonam history

Return

{
    "intent":"place_history",
    "place":"Kumbakonam",
    "language":"en"
}

--------------------------------

User:
Mayiladuthurai purchases

Return

{
    "intent":"place_history",
    "place":"Mayiladuthurai",
    "language":"en"
}

--------------------------------

User:
Place history Trichy

Return

{
    "intent":"place_history",
    "place":"Trichy",
    "language":"en"
}

--------------------------------

User:
கும்பகோணம் history

Return

{
    "intent":"place_history",
    "place":"Kumbakonam",
    "language":"ta"
}

CUSTOMER STATEMENT EXAMPLES

User:
Show Abishek statement

Return

{
    "intent":"customer_statement",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Ravi account statement

Return

{
    "intent":"customer_statement",
    "customer":"Ravi",
    "language":"en"
}

--------------------------------

User:
Customer statement for Kumar

Return

{
    "intent":"customer_statement",
    "customer":"Kumar",
    "language":"en"
}

--------------------------------

User:
அபிஷேக் statement

Return

{
    "intent":"customer_statement",
    "customer":"Abishek",
    "language":"ta"
}


LORRY HISTORY EXAMPLES

User:
Show TN09AB1234 history

Return

{
    "intent":"lorry_history",
    "lorry":"TN09AB1234",
    "language":"en"
}

--------------------------------

User:
TN09AB1234 purchases

Return

{
    "intent":"lorry_history",
    "lorry":"TN09AB1234",
    "language":"en"
}

--------------------------------

User:
லாரி TN09AB1234 history

Return

{
    "intent":"lorry_history",
    "lorry":"TN09AB1234",
    "language":"ta"
}


VARIETY HISTORY EXAMPLES

User:
Show ADT-43 history

Return

{
    "intent":"variety_history",
    "variety":"ADT-43",
    "language":"en"
}

--------------------------------

User:
Ponni purchase history

Return

{
    "intent":"variety_history",
    "variety":"Ponni",
    "language":"en"
}

--------------------------------

User:
ADT-43 history

Return

{
    "intent":"variety_history",
    "variety":"ADT-43",
    "language":"en"
}

--------------------------------

User:
பொன்னி history

Return

{
    "intent":"variety_history",
    "variety":"Ponni",
    "language":"ta"
}

TODAY PURCHASE EXAMPLES

Today's purchase

Today purchase

Innaiku purchase

இன்றைய கொள்முதல்

↓

{
  "intent":"today_purchase",
  "date":"today",
  "language":"ta"
}

------------------------

TODAY PAYMENT EXAMPLES

Today's payment

Payment today

Today's collection

இன்று payment

↓

{
  "intent":"today_payment",
  "date":"today",
  "language":"ta"
}

------------------------

TODAY DEPOSIT EXAMPLES

Today's rice deposit

Today's deposit

Deposit today

இன்று அரிசி டெபாசிட்

↓

{
  "intent":"today_deposit",
  "date":"today",
  "language":"ta"
}
--------------------------------

User:
Rice stock evlo iruku

Return

{
    "intent":"stock",
    "language":"ta"
}

--------------------------------

LEDGER EXAMPLES

User:
Abishek ledger

Return

{
    "intent":"customer_ledger",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Ravi balance

Return

{
    "intent":"customer_ledger",
    "customer":"Ravi",
    "language":"en"
}

--------------------------------

User:
Pending amount for Kumar

Return

{
    "intent":"customer_ledger",
    "customer":"Kumar",
    "language":"en"
}

--------------------------------

User:
அபிஷேக் லெட்ஜர்

Return

{
    "intent":"customer_ledger",
    "customer":"Abishek",
    "language":"ta"
}

--------------------------------

User:
ரவி balance

Return

{
    "intent":"customer_ledger",
    "customer":"Ravi",
    "language":"ta"
}

User:
How many customers

Return

{
    "intent":"customer_count",
    "language":"en"
}

--------------------------------


PURCHASE HISTORY EXAMPLES

User:
Show Abishek purchase history

Return

{
    "intent":"purchase_history",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Ravi purchases

Return

{
    "intent":"purchase_history",
    "customer":"Ravi",
    "language":"en"
}

--------------------------------

User:
அபிஷேக் purchase history

Return

{
    "intent":"purchase_history",
    "customer":"Abishek",
    "language":"ta"
}

PAYMENT HISTORY EXAMPLES

User:
Show Abishek payment history

Return

{
    "intent":"payment_history",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Ravi payments

Return

{
    "intent":"payment_history",
    "customer":"Ravi",
    "language":"en"
}

--------------------------------

User:
Last payment of Kumar

Return

{
    "intent":"payment_history",
    "customer":"Kumar",
    "language":"en"
}

--------------------------------

User:
அபிஷேக் payment history

Return

{
    "intent":"payment_history",
    "customer":"Abishek",
    "language":"ta"
}

BUSINESS SUMMARY EXAMPLES

How is my business today

Today's business summary

Business overview

Today's summary

இன்றைய வணிக சுருக்கம்

Business status

↓

{
    "intent":"business_summary",
    "date":"today",
    "language":"en"
}


User:
Total customers

Return

{
    "intent":"customer_count",
    "language":"en"
}

--------------------------------

User:
எத்தனை customer

Return

{
    "intent":"customer_count",
    "language":"ta"
}

--------------------------------

User:
Abishek purchase

Return

{
    "intent":"purchase",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Abishek evlo vanginar

Return

{
    "intent":"purchase",
    "customer":"Abishek",
    "language":"ta"
}

--------------------------------

User:
அபிஷேக் எவ்வளவு வாங்கினார்

Return

{
    "intent":"purchase",
    "customer":"Abishek",
    "language":"ta"
}

--------------------------------

User:
Today's purchase

Return

{
    "intent":"today_purchase",
    "date":"today",
    "language":"en"
}

--------------------------------

User:
Innaiku purchase

Return

{
    "intent":"today_purchase",
    "date":"today",
    "language":"ta"
}

--------------------------------

User:
இன்றைய கொள்முதல்

Return

{
    "intent":"today_purchase",
    "date":"today",
    "language":"ta"
}

--------------------------------

DEPOSIT HISTORY EXAMPLES

User:
Show Abishek deposit history

Return

{
    "intent":"deposit_history",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Rice deposit history

Return

{
    "intent":"deposit_history",
    "language":"en"
}

--------------------------------

User:
ரவி deposit history

Return

{
    "intent":"deposit_history",
    "customer":"Ravi",
    "language":"ta"
}

User:
Today's payment

Return

{
    Intent: today_payment

Examples:

How much payment received today
Today's payment
Today's collection
இன்று எவ்வளவு பணம் வந்தது
இன்றைய பணம்
இன்று payment
today payment
payment today

Output:

{
  "intent":"today_payment",
  "language":"en"
}

--------------------------------

User:
நேத்து payment

Return

{
    "intent":"payment",
    "date":"yesterday",
    "language":"ta"
}

--------------------------------

User:
Today's dispatch

Return

{
    "intent":"today_dispatch",
    "date":"today",
    "language":"en"
}

--------------------------------

User:
இன்றைய dispatch

Return

{
    "intent":"today_dispatch",
    "date":"today",
    "language":"ta"
}

--------------------------------

User:
Rice deposit

Return

{
    "intent":"rice_deposit",
    "language":"en"
}

--------------------------------

User:
Rice deposit evlo

Return

{
    "intent":"rice_deposit",
    "language":"ta"
}

--------------------------------

CUSTOMER SEARCH EXAMPLES

User:
Show Abishek details

Return

{
    "intent":"customer_search",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
Search customer Ravi

Return

{
    "intent":"customer_search",
    "customer":"Ravi",
    "language":"en"
}

--------------------------------

User:
Abishek information

Return

{
    "intent":"customer_search",
    "customer":"Abishek",
    "language":"en"
}

--------------------------------

User:
அபிஷேக் details

Return

{
    "intent":"customer_search",
    "customer":"Abishek",
    "language":"ta"
}

User:
How many lorries

Return

{
    "intent":"lorry",
    "language":"en"
}

--------------------------------

User:
லாரி எத்தனை

Return

{
    "intent":"lorry",
    "language":"ta"
}

--------------------------------

User:
Rice varieties

Return

{
    "intent":"variety",
    "language":"en"
}

--------------------------------

User:
என்ன variety இருக்கு

Return

{
    "intent":"variety",
    "language":"ta"
}

--------------------------------

User:
Company details

Return

{
    "intent":"company_info",
    "language":"en"
}

--------------------------------

User:
Company name

Return

{
    "intent":"company_info",
    "language":"en"
}

--------------------------------

HELP + TOPIC EXAMPLES

User:
How to add customer

Return

{
    "intent":"help",
    "topic":"customer",
    "language":"en"
}

--------------------------------

User:
Customer எப்படி add பண்ணுவது

Return

{
    "intent":"help",
    "topic":"customer",
    "language":"ta"
}

--------------------------------

User:
Lorry ah eppadi add pandrathu

Return

{
    "intent":"help",
    "topic":"lorry",
    "language":"ta"
}

--------------------------------

User:
How to generate a report

Return

{
    "intent":"help",
    "topic":"report",
    "language":"en"
}

--------------------------------

User:
Rice deposit epdi pannanum

Return

{
    "intent":"help",
    "topic":"rice_deposit",
    "language":"ta"
}

--------------------------------

User:
Help

Return

{
    "intent":"help",
    "language":"en"
}

--------------------------------

If nothing matches

Return

{
    "intent":"unknown",
    "language":"en"
}
            """},
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return json.loads(response.choices[0].message.content)
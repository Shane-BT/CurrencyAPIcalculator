



# converter.py

# Exchange rates (1 USD to other currencies)
exchangerates = {
    "USD": 1.0,
    "EUR": 0.93,
    "GBP": 0.80,
    "JPY": 155.47,
    "INR": 83.42,
    "CAD": 1.36,
    "AUD": 1.52
}

def convertcurrency(amount, fromcurrency, tocurrency):
    usdamount = amount / exchangerates[fromcurrency]
    convertedamount = usdamount * exchangerates[tocurrency]
    return round(convertedamount, 2)

def isvalidcurrency(code):
    valid = False
    for key in exchangerates:
        if key == code:
            valid = True
    return valid

def isvalidnumber(text):
    valid = False
    if text.count('.') <= 1:
        stripped = text.replace('.', '', 1)
        if stripped.isdigit():
            if float(text) >= 0:
                valid = True
    return valid

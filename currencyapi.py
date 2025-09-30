



# main.py

from currencyconverter import convertcurrency, isvalidcurrency, isvalidnumber

def main():
    print(" Welcome to the Currency Converter!\n")
    print("Available currencies: USD, EUR, GBP, JPY, INR, CAD, AUD")

    fromcurrency = input("Enter source currency code (e.g., USD): ").upper()
    if not isvalidcurrency(fromcurrency):
        print(" Invalid source currency.")
        return

    tocurrency = input("Enter target currency code (e.g., EUR): ").upper()
    if not isvalidcurrency(tocurrency):
        print(" Invalid target currency.")
        return

    amount_str = input("Enter amount in " + fromcurrency + ": ")
    if not isvalidnumber(amount_str):
        print(" Please enter a valid non-negative number.")
        return

    amount = float(amount_str)
    result = convertcurrency(amount, fromcurrency, tocurrency)
    print()
    print("✅ " + str(amount) + " " + fromcurrency + " is equal to " + str(result) + " " + tocurrency + ".")

if __name__ == "__main__":
    main()

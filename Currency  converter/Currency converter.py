class CurrencyConverter:
    def __init__(self):
        self.rates = {
            'USD': {'ZAR': 18.50, 'EUR': 0.88, 'GBP': 0.76},
            'ZAR': {'USD': 0.054, 'EUR': 0.048, 'GBP': 0.041},
            'EUR': {'USD': 1.14, 'ZAR': 20.83, 'GBP': 0.86},
            'GBP': {'USD': 1.32, 'EUR': 1.16, 'ZAR': 24.35}
        }

    def convert(self, from_currency, to_currency, amount):
        if from_currency != to_currency:
            rate = self.rates[from_currency][to_currency]
            result = amount * rate
            return f"{amount} {from_currency} = {result:.2f} {to_currency}"
        else:
            return f"{amount} {from_currency} = {amount} {to_currency}"

def main():
    converter = CurrencyConverter()
    while True:
        print("\nCurrencies: USD, ZAR, EUR, GBP")
        print("1. Convert Currency")
        print("2. Quit")
        choice = input("Choose: ")
        if choice == "1":
            from_currency = input("From currency (e.g., USD, ZAR): ").upper()
            to_currency = input("To currency (e.g., USD, ZAR): ").upper()
            amount = float(input("Amount: "))
            print(converter.convert(from_currency, to_currency, amount))
        elif choice == "2":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

class TemperatureConverter:
    def __init__(self):
        pass

    def celsius_to_fahrenheit(self, celsius):
        return (celsius * 9/5) + 32

    def fahrenheit_to_celsius(self, fahrenheit):
        return (fahrenheit - 32) * 5/9

    def celsius_to_kelvin(self, celsius):
        return celsius + 273.15

    def kelvin_to_celsius(self, kelvin):
        return kelvin - 273.15

    def fahrenheit_to_kelvin(self, fahrenheit):
        return (fahrenheit - 32) * 5/9 + 273.15

    def kelvin_to_fahrenheit(self, kelvin):
        return (kelvin - 273.15) * 9/5 + 32

def main():
    converter = TemperatureConverter()
    while True:
        print("\n1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Celsius to Kelvin")
        print("4. Kelvin to Celsius")
        print("5. Fahrenheit to Kelvin")
        print("6. Kelvin to Fahrenheit")
        print("7. Quit")
        choice = input("Choose: ")
        if choice == "1":
            celsius = float(input("Enter temperature in Celsius: "))
            print(f"{celsius}°C = {converter.celsius_to_fahrenheit(celsius):.2f}°F")
        elif choice == "2":
            fahrenheit = float(input("Enter temperature in Fahrenheit: "))
            print(f"{fahrenheit}°F = {converter.fahrenheit_to_celsius(fahrenheit):.2f}°C")
        elif choice == "3":
            celsius = float(input("Enter temperature in Celsius: "))
            print(f"{celsius}°C = {converter.celsius_to_kelvin(celsius):.2f} K")
        elif choice == "4":
            kelvin = float(input("Enter temperature in Kelvin: "))
            print(f"{kelvin} K = {converter.kelvin_to_celsius(kelvin):.2f}°C")
        elif choice == "5":
            fahrenheit = float(input("Enter temperature in Fahrenheit: "))
            print(f"{fahrenheit}°F = {converter.fahrenheit_to_kelvin(fahrenheit):.2f} K")
        elif choice == "6":
            kelvin = float(input("Enter temperature in Kelvin: "))
            print(f"{kelvin} K = {converter.kelvin_to_fahrenheit(kelvin):.2f}°F")
        elif choice == "7":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

def convert_temperature():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose an option: ").strip()

    if choice not in ("1", "2"):
        print("Invalid choice.")
        return

    try:
        temp = float(input("Enter temperature: "))
    except ValueError:
        print("Invalid temperature. Please enter a number.")
        return

    if choice == "1":
        print(f"{temp}°C = {temp * 9 / 5 + 32:.2f}°F")
    else:
        print(f"{temp}°F = {(temp - 32) * 5 / 9:.2f}°C")
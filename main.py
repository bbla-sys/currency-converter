import requests
import json
from pathlib import Path
BASE_DIR = Path(__file__).parent
CACHE_FILE = BASE_DIR/"last_rate.json"
currencies = {
    "1": "NOK",
    "2": "USD",
    "3": "GBP",
    "4": "SEK",
    "5": "DKK",
    "6": "CHF",
    "7": "PLN",
    "8": "CZK",
    "9": "JPY",
    "10": "CAD"
}
print("Choose currency: ")
for number, currency in currencies.items():
    print(number +".", currency)
while True:
    choice = input("Choose: ")
    if choice in currencies:
        selected_currency = currencies[choice]
        break
url = "https://api.frankfurter.app/latest"
try:
    response = requests.get(url, timeout = 10)
    response.raise_for_status()
    data = response.json()
    rates = data["rates"]
    with open(CACHE_FILE, "w") as file:
        json.dump ({"rates": rates}, file)
        rate = rates[selected_currency]
except requests.RequestException:
    print("Connection error")
    try:
        with open(CACHE_FILE, "r") as file:
            saved_data = json.load(file)
        saved_rates=saved_data["rates"]
        saved_rate=saved_rates[selected_currency]
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        print("No saved rate available.")
        exit()
    print(f"Last saved rate: 1 EUR = "f"{saved_rate}{selected_currency}")
    while True:
        print("Use saved rate?")
        print("1. Yes")
        print("2. No")
        saved_choice=input("Choose: ")
        if saved_choice =="1":
            rate=saved_rate
            print("Using saved rates.")
            break
        elif choice=="2":
            print("Convertion cancelled.")
            exit
        else:
            print("Invalid option.")
while True:
    try:
        amount = float(input("Enter amount in EUR: "))
        break
    except ValueError:
        print("Please enter a valid number.")
result = amount*rate
print(f"{amount} EUR = {result:.2f} {selected_currency}")
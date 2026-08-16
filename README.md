# Currency Converter

A Python currency converter that uses live exchange rates from an external API.

## Features

- Converts EUR to 10 different currencies
- Gets current exchange rates from the Frankfurter API
- Saves the latest exchange rates locally
- Works with the last saved rates if the API connection fails
- Validates currency selection and amount input
- Allows the user to accept or reject a saved exchange rate

## Supported currencies

- NOK
- USD
- GBP
- SEK
- DKK
- CHF
- PLN
- CZK
- JPY
- CAD

## How it works

The user selects a currency and enters an amount in EUR.

The program requests the latest exchange rates from the API and calculates the converted amount.

If the connection fails, the program checks for previously saved exchange rates and allows the user to continue using the saved rate.

## Technologies

- Python
- Requests
- JSON
- REST API

## Run the project
Install the Requests library:

`bash
pip install requests
import requests
import sys

API_URL = "https://api.frankfurter.dev/v1"

CURRENCIES = [
    "EUR",
    "GBP",
    "JPY",
    "CHF",
    "AUD",
    "CAD",
    "NZD",
    "CNY",
    "RUB"
]

def get_usd_rates():
    try:
        url = f"{API_URL}/latest?from=USD"
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("date"), data.get("rates")

    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}", file=sys.stderr)
        return None, None

    except ValueError as e:
        print(f"JSON parsing error: {e}", file=sys.stderr)
        return None, None

def main():
    date, rates = get_usd_rates()

    if rates is None:
        print("Failed to get currency rates.", file=sys.stderr)
        return

    print(f"\n💰 CURRENCY RATES TO USD (as of {date})")
    print("=" * 40)
    print(f"{'Currency':<6} {'Rate':>10}")
    print("-" * 40)

    for currency in CURRENCIES:
        rate = rates.get(currency)
        if rate is not None:
            print(f"{currency:<6} {rate:>10.4f}")
        else:
            print(f"{currency:<6} {'no data':>10}")

    eur_rate = rates.get("EUR")
    if eur_rate is not None:
        print(f"\n📌 1 USD = {eur_rate:.4f} EUR")
        print(f"   1 EUR = {1 / eur_rate:.4f} USD")

if __name__ == "__main__":
    main()
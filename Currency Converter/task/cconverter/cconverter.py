import requests
cache = {}

currency = str(input()).lower()
url = f"http://www.floatrates.com/daily/{currency}.json"
response = requests.get(url).json()
cache['usd'] = response.get("usd")
cache['eur'] = response.get("eur")

while True:
    exchange = str(input()).lower()
    if not exchange:
        break

    amount = int(input())

    print("Checking the cache...")
    if exchange in cache:
        print("Oh! It is in the cache!")
    else:
        print("Sorry, but it is not in the cache!")
        cache[exchange] = response.get(exchange)  # Changed from "exchange" to exchange (the variable)

    if cache[exchange]:
        print(f"You received {round((cache[exchange]['rate'] * amount), 2)} {cache[exchange]['code']}")
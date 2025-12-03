import requests
url = "https://api.chucknorris.io/jokes/random"
try:
    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    print("Here's a random Chuck Norris joke for you:")
    print(data['value'])

except requests.exceptions.RequestException as e:
    print("Something went wrong.")
    print(e)

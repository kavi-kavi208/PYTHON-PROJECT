import requests

url = "https://v2.jokeapi.dev/joke/Any?type=twopart"

count = int(input("How many jokes do you want? "))

for i in range(count):

    response = requests.get(url, timeout=10)

    if response.status_code == 200:

        data = response.json()

        print("\nJOKE", i + 1)
        print("Category:", data["category"])
        print("Setup:", data["setup"])
        print("Punchline:", data["delivery"])

    else:
        print("API Error!")
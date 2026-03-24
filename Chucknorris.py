import requests

while True:
    input("Press Enter to see a Chuck Norris joke...")
    
    response = requests.get("https://api.chucknorris.io/jokes/random")
    
    if response.status_code == 200:
        data = response.json()
        joke = data.get("value")
        print(joke)
    else:
        print(f"Failed to retrieve joke. Status code: {response.status_code}")
import requests

def extract_data():
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print("Data extracted successfully!")
        return data
    else:
        print("Failed to extract data")
        return None
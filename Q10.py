import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)
    if response.status_code == 200:
        users = response.json()
        print("User Details:")
        for user in users:
            print(f"Name: {user['name']} | Email: {user['email']} | Phone: {user['phone']}")    
        print("-" * 50)

        with open('users.json', 'w') as file:
            json.dump(users, file, indent=4)
        print("Total number of users fetched:", len(users))
    else:
        print("Failed to fetch users. Status code:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Network/API Error:", e)
except Exception as e:
    print("An error occurred:", e)

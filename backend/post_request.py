import requests
url = "https://jsonplaceholder.typicode.com/posts"
my_data = {
    "title": "My first post",
    "body": "This is the content of my post.",
    "userId": 1
}
response = requests.post(url, json=my_data)

print("status code:", response.status_code)

print(response.json())

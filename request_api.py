import requests
import json


with open("data/data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

ticket = data[1]

url = "http://127.0.0.1:8000/api/v1/tickets/analyze"
response = requests.post(url, json=ticket)
print(response.status_code)
print(response.json())
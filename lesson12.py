# Lesson 12 — APIs and JSON

# GET Request
import json
student = {
    "name": "John Doe",
    "age": 21,
    "learning": ["True"]
}

json_data = json.dumps(student)
print(json_data)
print(type(json_data))

type(student)
type(json_data)

import json

json_data = '{"name": "Neha", "age": 22, "learning": true}'

student = json.loads(json_data)

print(student)
print(type(student))
print(student["name"])

employee = {
    "name": "Neha",
    "age": 22,
    "experience": 0,
    "learning": True
}
json_data = json.dumps(employee)

print(json_data)
print(type(json_data))

json_data = json.loads(json_data)

print(json_data)
print(type(json_data))

import requests
# We'll use a free practice API called JSONPlaceholder.

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
print(response.status_code)
print(response.text)

import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

data = response.json()

print(type(data))

print(data["name"])
print(data["email"])
print(data["address"]["city"])
print(data["company"]["name"])

#POST Request

import requests
url = "https://jsonplaceholder.typicode.com/users"
new_user = {
    "name": "Neha",
    "email": "neha@ehhbciu",
    "role": "AI engineer"
}
response = requests.post(url, json = new_user)
print(response.status_code)
print(response.json())

import requests
url ="https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
if response.status_code == 200:
    print("Request successful")
    print(response.json())
else:
    print("Request failed: ", response.status_code)


import requests
url = "https://jsonplaceholder.typicode.com/users/1"

try:
    response = requests.get(url,timeout=10)
    response.raise_for_status()  
    # Raise an exception for HTTP errors
    data = response.json()
    print(data["name"])
except requests.exceptions.RequestException as e:
    print("API erroe: ", e)


import requests

user_id = 1

url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

response = requests.get(url)

print(response.status_code)

data = response.json()

print(data)
print(type(data))

print(data["name"])
print(data["email"])
print(data["address"]["city"])
print(data["company"]["name"])

try:
    response = requests.get(url, timeout = 10)
    response.raise_for_status()
    data = response.json()

    print(("Name: ", data["name"]))
    print("Email: ", data["email"])
    print("City: ", data["address"]["city"])
    print("Company: ", data["company"]["name"])

except requests.exceptions.RequestExeption as e:
    print("API error: ", e)

### FINAL PROGRAM

def get_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("Name:", data["name"])
        print("Email:", data["email"])
        print("City:", data["address"]["city"])
        print("Company:", data["company"]["name"])

    except requests.exceptions.RequestException as e:
        print("API error:", e)


get_user(1)
get_user(2)
get_user(999)
import requests
url="http://127.0.0.1:8000/"
myapi = requests.get(url).json()
pice_of_myapi=myapi["MyFriend"][0][1]
print(myapi)
print(pice_of_myapi)

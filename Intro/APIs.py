import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
# this is just a variable which builds de url inserting vars previosly def

# Make the request
response = requests.get(url) # we use here requests lib --> API call - is it 200 - OK?
data = response.json() # we save data wheather of coordinates in a JSON

print(data) # this is a dict type

print(data["latitude"])

print(data.keys())

print(data["current"]["temperature_2m"])

temp=data["current"]["temperature_2m"]
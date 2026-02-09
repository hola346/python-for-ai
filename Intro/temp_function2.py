import requests

def get_weather(latitude, longitude):
    response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
    data = response.json()
    return data['current']['temperature_2m']

# Get temperature for different cities
paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

#print(f"Paris: {paris_temp}°C")
#print(f"London: {london_temp}°C")
#print(f"Tokyo: {tokyo_temp}°C")

#####################################################################
#####################################################################

def get_coordinates(city):
    response2=requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=10&language=en&format=json")
    data2 = response2.json()
    lat=(data2['results'][0]['latitude'])
    #lat=(data2['latitude'])
    longi=(data2['results'][0]['longitude'])
    return lat, longi

def get_city():
    city=input("Enter city: ")
    x,y =get_coordinates(city)
    print(f"{city} coordinates: {x,y}")
    return city,x,y

#city,x,y=get_city()
#city_temp=get_weather(x,y)
#print(f"{city} Temperature: {city_temp}")
#print(lat, longi)
#print(lat,longi)
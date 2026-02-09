import requests
import temp_function2
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os


# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API (YYYY-MM-DD)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# Get Paris weather for past week

city1,x,y=temp_function2.get_city()
city2,w,z=temp_function2.get_city()

def get_coords_for_cities(x,y):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={x}&longitude={y}&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
    response = requests.get(url)
    data = response.json()
    print(data)
    return data

data_city1=get_coords_for_cities(x,y)
data_city2=get_coords_for_cities(w,z)


###################################################

# Extract the daily data
daily_data1 = data_city1['daily']
daily_data2 = data_city2['daily']

# Create a DataFrame
df1 = pd.DataFrame({
    'date': daily_data1['time'],
    'max_temp': daily_data1['temperature_2m_max'],
    'min_temp': daily_data1['temperature_2m_min']
})

df2 = pd.DataFrame({
    'date': daily_data2['time'],
    'max_temp': daily_data2['temperature_2m_max'],
    'min_temp': daily_data2['temperature_2m_min']
})

# Convert date strings to datetime
df1['date'] = pd.to_datetime(df1['date'])
df2['date'] = pd.to_datetime(df2['date'])
# we declare dates as date format so it will operate later

print(df1)
print(df2)

############################################



# Create the plot
plt.figure(figsize=(10, 6))
plt.plot(df1['date'], df1['max_temp'], marker='o', label=f'Max Temp {city1}')
plt.plot(df1['date'], df1['min_temp'], marker='o', label=f'Min Temp {city1}')
plt.plot(df2['date'], df2['max_temp'], marker='o', label=f'Max Temp {city2}')
plt.plot(df2['date'], df2['min_temp'], marker='o', label=f'Min Temp {city2}')

# Add labels and title
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title(f'{city1} - {city2} Comparison Weather - Past 7 Days')
plt.legend()

# Rotate x-axis labels for readability
plt.xticks(rotation=45)
plt.tight_layout()

# Save the plot
plt.savefig('weather_chart.png')
plt.show()

###################################################


# Create data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Save to CSV
df1.to_csv(f'data/{city1}_{city2}_weather.csv', index=False)
print(f"Data saved to data/{city1}_{city2}weather.csv")
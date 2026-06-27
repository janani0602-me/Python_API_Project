# Import necessary modules
import requests
import json
from datetime import datetime

# Step 1: Get city name from user
city = input("Enter city name: ")

# Step 2: Create API URL (using wttr.in - free and no API key needed)
url = f"https://wttr.in/{city}?format=j1"

try:
    # Step 3: Fetch data from API
    response = requests.get(url)
    response.raise_for_status()  # Check if request was successful
    
    # Step 4: Convert JSON data to Python dictionary
    weather_data = response.json()
    
    # Step 5: Extract temperature and humidity
    current = weather_data['current_condition'][0]
    temperature = current['temp_C']
    humidity = current['humidity']
    weather_desc = current['weatherDesc'][0]['value']
    
    # Step 6: Get current time for report
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Step 7: Create report text
    report = f"""
==================== WEATHER REPORT ====================
City: {city}
Date & Time: {now}
Temperature: {temperature}°C
Humidity: {humidity}%
Weather: {weather_desc}
=======================================================
"""
    
    # Step 8: Display report in terminal
    print(report)
    
    # Step 9: Save report to file
    filename = f"weather_{city}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(filename, 'w') as file:
        file.write(report)
    
    print(f"✅ Report saved as: {filename}")
    
except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching weather data: {e}")
    print("💡 Check your internet connection or city name")
    
except KeyError as e:
    print(f"❌ Error: Could not find weather data for '{city}'")
    print("💡 Please check if the city name is correct")
    
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
import requests
import os
from dotenv import load_dotenv
from datetime import date, timedelta
import pandas as pd

load_dotenv()

# Setting API endpoint and params for request
url = "https://serpapi.com/search"
API_KEY = os.getenv("API_KEY")

def get_flights_for_date(outbound_date):
    params = {
    "engine": "google_flights",
    "departure_id": "SDQ",
    "arrival_id": "MCO",          
    "outbound_date": outbound_date.isoformat(), 
    "type": "2",                   
    "currency": "USD",
    "api_key": API_KEY
    }

    # request from API to load into dataframe
    r = requests.get(url, params=params)
    flights = r.json()
    itineraries = flights.get('best_flights') or flights.get('other_flights', [])

    return itineraries

# Dates desired to loop through
start_period = date(2027, 9, 1)
end_period = date(2027, 9, 15)

dates = [start_period + timedelta(days=i) for i in range((end_period - start_period).days + 1)]

# Loop through each date and get flights
all_itineraries = []
for d in dates:
    itineraries = get_flights_for_date(d)
    if not itineraries:

        continue

    for flight in itineraries:
        price = flight.get('price')
        segments = flight.get('flights', [])
        departure_airport = segments[0].get('departure_airport')
        departure_id = departure_airport.get('id', []) 
        arrival_airport = segments[0].get('arrival_airport')
        arrival_id = arrival_airport.get('id', [])
        airline = segments[0].get('airline') 
        print(f"Flight Price: {price}, Departure: {departure_id}, Arrival: {arrival_id}, Airline: {airline}")

        all_itineraries.append({
            "date": d.isoformat(),
            "price": price,
            "departure": departure_id,
            "arrival": arrival_id,
            "airline": airline
        })

# Converting the list of itineraries to a DataFrame
df = pd.DataFrame(all_itineraries)
print(df.head())
print(f'\nNumber of flights found: {len(all_itineraries)}')

import requests
import os
from dotenv import load_dotenv

load_dotenv()

# Setting API endpoint and params for request
url = "https://serpapi.com/search"
API_KEY = os.getenv("API_KEY")

params = {
    "engine": "google_flights",
    "departure_id": "SDQ",
    "arrival_id": "MCO",          
    "outbound_date": "2026-12-25", 
    "type": "2",                   
    "currency": "USD",
    "api_key": API_KEY
}

# request from API to load into dataframe
r = requests.get(url, params=params)
flights = r.json()

itineraries = flights.get('best_flights')

for flight in itineraries:
    price = flight.get('price')
    print(f"Flight Price: {price}")

print(f'Number of flights found: {len(itineraries)}')
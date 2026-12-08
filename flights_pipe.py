import requests
import os
from dotenv import load_dotenv
from datetime import date

load_dotenv()

# Setting dates to search for flights
starting_date = date(2026, 9, 1)
ending_date = date(2026, 11, 31)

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
    segments = flight.get('flights', [])
    departure_airport = segments[0].get('departure_airport')
    departure_id = departure_airport.get('id', []) 
    arrival_airport = segments[0].get('arrival_airport')
    arrival_id = arrival_airport.get('id', [])
    airline = segments[0].get('airline') 
    print(f"Flight Price: {price}, Departure: {departure_id}, Arrival: {arrival_id}, Airline: {airline}")

print(f'Number of flights found: {len(itineraries)}')

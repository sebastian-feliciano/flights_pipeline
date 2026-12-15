import requests
import os
from dotenv import load_dotenv
from datetime import date, timedelta
import pandas as pd

load_dotenv()

url = "https://serpapi.com/search"
API_KEY = os.getenv("API_KEY")

# payload for the request to SerpApi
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
    r = requests.get(url, params=params)
    flights = r.json()
    return flights.get('best_flights') or flights.get('other_flights', [])

# Getting flight data for date ranges
def get_flights_dataframe():
    start_period = date(2027, 9, 1)
    end_period = date(2027, 9, 15)
    dates = [start_period + timedelta(days=i) for i in range((end_period - start_period).days + 1)]

    all_itineraries = []

    # Loop through each date and get flight data
    for d in dates:
        itineraries = get_flights_for_date(d)
        if not itineraries:
            continue

        for flight in itineraries:
            segments = flight.get('flights', [])
            if not segments:
                continue

            segment = segments[0]
            departure_airport = segment.get('departure_airport') or {}
            arrival_airport = segment.get('arrival_airport') or {}

            all_itineraries.append({
                "date": d.isoformat(),
                "price": flight.get('price'),
                "departure": departure_airport.get('id'),
                "arrival": arrival_airport.get('id'),
                "airline": segment.get('airline')
            })

    return pd.DataFrame(all_itineraries)

# Script output for testing purposes
df = get_flights_dataframe()
print(df.head())
print(f"\nNumber of flights found: {len(df)}")

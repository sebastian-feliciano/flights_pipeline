import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = "https://serpapi.com/search"
API_KEY = os.getenv("API_KEY")


params = {
    "engine": "google_flights",
    "departure_id": "SDQ",
    "arrival_id": "MCO",          
    "outbound_date": "2026-12-15", 
    "type": "2",                   
    "currency": "USD",
    "api_key": API_KEY
}

r = requests.get(url, params=params)
print(r.json())
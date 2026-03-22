import requests
from config import API_KEY, BASE_URL

def get_places(query, location):
    """
    Fetch local businesses from Foursquare API.
    If API_KEY is missing or fake, return mock data for local testing.
    """
    # If API key is missing or fake, return mock data
    if not API_KEY or API_KEY == "FAKE_KEY":
        return [
            {"name": "Cafe Mock", "location": {"formatted_address": "123 Kigali St"}},
            {"name": "Mock Restaurant", "location": {"formatted_address": "456 Downtown Ave"}},
            {"name": "Salon Sample", "location": {"formatted_address": "789 Main Ave"}},
        ]

    # Real API call
    headers = {"Authorization": "{}".format(API_KEY)}
    params = {"query": query, "near": location, "limit": 10}

    response = requests.get(BASE_URL, headers=headers, params=params)

    if response.status_code != 200:
        raise Exception(f"API returned status code {response.status_code}")

    data = response.json()
    return data.get("results", [])

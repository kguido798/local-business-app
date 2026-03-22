import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.foursquare.com/v3/places/search"
DEFAULT_LOCATION = "Kigali"

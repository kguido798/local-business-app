from flask import Flask, render_template, request
from utils.api import get_places
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    # Get search query and location from user input
    query = request.args.get("query", "restaurant")  # default: restaurant
    location = request.args.get("location", "Kigali")  # default: Kigali

    try:
        # Fetch businesses using the API function
        places = get_places(query, location)

        if not places:
            # If no results returned
            message = "No businesses found for your search."
            return render_template("index.html", places=[], message=message)

        # Render results
        return render_template("index.html", places=places, message=None)

    except Exception as e:
        # Handle errors gracefully
        message = "Error fetching data: {}".format(e)
        return render_template("index.html", places=[], message=message)

if __name__ == "__main__":
    app.run(debug=True)

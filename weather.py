import os
import requests
from dotenv import load_dotenv

# Load the key from the .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")


def get_weather(city):
    # Task 3: No logging of city names to protect user privacy (GDPR/HIPAA)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

    try:
        response = requests.get(url)

        # Task 2: Handle Rate Limiting
        if response.status_code == 429:
            return "Error: Too many requests. Please wait."

        return response.json()
    except Exception as e:
        return "Connection Error"


if __name__ == "_main_":
    print(get_weather("Hyderabad"))
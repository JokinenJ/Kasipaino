import os
import requests
from dotenv import load_dotenv

# Ympäristömuuttujien lataus .env -tiedostosta
load_dotenv()

PREDICTION_URL = os.getenv("AZURE_PREDICTION_URL")
PREDICTION_KEY = os.getenv("AZURE_PREDICTION_KEY")

# Kuvan tunnistus
def classify_image(image_path):

    # Virheen nosto Azure-asetusten puuttuessa
    if not PREDICTION_URL or not PREDICTION_KEY:
        raise ValueError("Azure-asetukset puuttuvat .env-tiedostosta.")

    # API-pyynnön otsaketietojen määrittely
    headers = {
        "Prediction-Key": PREDICTION_KEY,
        "Content-Type": "application/octet-stream"
    }

    # Kuvatiedoston avaus binäärimuodossa ja sen liittäminen API-kutsuun
    with open(image_path, "rb") as image:
        response = requests.post(
            PREDICTION_URL,
            headers=headers,
            data=image,
            timeout=30
        )

    # Virheen nosto API-kutsun epäonnistuessa
    response.raise_for_status()

    # JSON-vastauksen muunnos Python-objektiksi (sanakirjaksi)
    return response.json()


# This model will allow Streamlit to communicate with FastAPI.
# !-------------------------------------------------------------

import os
import requests

API_BASE_URL = os.getenv(
    "API_BASE_URL",
    "http://localhost:8501"
)

def check_backend():

    try:
        response = requests.get(
            f"{API_BASE_URL}/health",
            timeout = 5
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as error:

        return {
            "status" : "unavailable",
            "error" : str(error)
        }
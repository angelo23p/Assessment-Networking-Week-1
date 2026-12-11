"""Functions that interact with the Postcode API."""

import requests as req
import os
import json

CACHE_FILE = "./postcode_cache.json"

def load_cache() -> dict:
    """Loads the cache from a file and converts it from JSON to a dictionary."""
    # This function is used in Task 3, you can ignore it for now.
    ...


def save_cache(cache: dict):
    """Saves the cache to a file as JSON"""
    # This function is used in Task 3, you can ignore it for now.
    ...



def validate_postcode(postcode: str) -> bool:
    """Checks whether a postcode is valid using the Postcodes API"""
    if not isinstance(postcode, str):
        raise TypeError("Function expects a string.")

    url = f"https://api.postcodes.io/postcodes/{postcode}/validate"

    response = req.get(url)

    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()

    return data["result"]

def get_postcode_for_location(lat: float, long: float) -> str:
    """Returns the name of the nearest postcode"""

    if not isinstance(lat, float) or not isinstance(long, float):
        raise TypeError("Function expects two floats.")

    url = f"https://api.postcodes.io/postcodes?lon={long}&lat={lat}"

    response = req.get(url)

    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()

    if not data['result']:
        raise ValueError("No relevant postcode found.")

    return data['result'][0]["postcode"]


def get_postcode_completions(postcode_start: str) -> list[str]:
    """Returns matching postcodes"""

    if not isinstance(postcode_start, str):
        raise TypeError("Function expects a string.")

    url = f"https://api.postcodes.io/postcodes/{postcode_start}/autocomplete"

    response = req.get(url)
    
    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()

    return data['result']



def get_postcodes_details(postcodes: list[str]) -> dict:
    """Returns postcode information for multiple locations"""

    if not isinstance(postcodes, list):
        raise TypeError("Function expects a list of strings.")

    for postcode in postcodes:
        if not isinstance(postcode, str):
            raise TypeError("Function expects a list of strings.")

    url = "https://api.postcodes.io/postcodes"

    payload = {
        "postcodes":postcodes
    }

    response = req.post(url, json=payload)

    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()

    return data["result"]
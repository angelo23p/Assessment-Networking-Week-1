"""Functions that interact with the Postcode API."""

import requests as req
import os
import json

CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),"postcode_cache.json")

def load_cache() -> dict:
    """Loads the cache from a file and converts it from JSON to a dictionary."""


    if not os.path.exists(CACHE_FILE):
        return {}

    with open(CACHE_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data
    


def save_cache(cache: dict):
    """Saves the cache to a file as JSON"""
    
    with open(CACHE_FILE, "w", encoding= "utf-8") as file:
        json.dump(cache, file, indent=4)



def validate_postcode(postcode: str) -> bool:
    """Checks whether a postcode is valid using the Postcodes API"""
    if not isinstance(postcode, str):
        raise TypeError("Function expects a string.")

    cache = load_cache()

    if postcode in cache and "valid" in cache[postcode]:
        return cache[postcode]["valid"]

    url = f"https://api.postcodes.io/postcodes/{postcode}/validate"

    response = req.get(url)

    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()
    result = data["result"]

    if postcode not in cache:
        cache[postcode] = {}

    cache[postcode]["valid"] = result

    save_cache(cache)

    return result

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

    cache = load_cache()

    if postcode_start in cache and "completions" in cache[postcode_start]:
        return cache[postcode_start]["completions"]

    url = f"https://api.postcodes.io/postcodes/{postcode_start}/autocomplete"

    response = req.get(url)
    
    if response.status_code >= 500:
        raise req.RequestException("Unable to access API.")

    data = response.json()
    result = data['result']

    if postcode_start not in cache:
        cache[postcode_start] = {}

    cache[postcode_start]["completions"] = result

    save_cache(cache)

    return result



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
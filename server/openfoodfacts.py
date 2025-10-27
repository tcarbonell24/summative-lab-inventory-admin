import requests

# Base URL for OpenFoodFacts product API
BASE_URL = "https://world.openfoodfacts.org/api/v0/product"


def fetch_product_by_barcode(barcode):
    # Fetch a single product from OpenFoodFacts using its barcode
    # Returns the JSON response if successful, otherwise None
    url = f"{BASE_URL}/{barcode}.json"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        # Catch network errors or HTTP errors
        return None

def fetch_product_by_name(name):
    # Search for a product on OpenFoodFacts by its name
    # Returns the JSON response with search results, or None if there was an error
    search_url = "https://world.openfoodfacts.org/cgi/search.pl"
    params = {
        "search_terms": name,
        "search_simple": 1,
        "action": "process",
        "json": 1
    }
    try:
        response = requests.get(search_url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        # Catch network errors or HTTP errors
        return None

import pytest
from server.openfoodfacts import fetch_product_by_barcode, fetch_product_by_name

class TestOpenFoodFacts:
    # Tests for OpenFoodFacts API fetch functions

    def test_fetch_by_barcode(self):
        # Fetch a product by barcode and check that the response contains a 'product' key
        product = fetch_product_by_barcode("0016000275331")
        assert product is not None
        assert "product" in product

    def test_fetch_by_name(self):
        # Fetch a product by name and check that the response contains 'products' or 'product'
        product = fetch_product_by_name("Coca Cola")
        assert product is not None
        assert "products" in product or "product" in product

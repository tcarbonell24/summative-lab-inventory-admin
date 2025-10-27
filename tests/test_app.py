import pytest
from server.app import app
from server.data_store import get_all_items

class TestApp:
    # Tests for the Flask app routes

    def test_contract_route(self):
        # Test that the /contract/1 route exists and returns a successful response
        response = app.test_client().get('/contract/1')
        assert response.status_code == 200

    def test_contract_data(self):
        # Test that /contract/1 returns JSON containing 'id' and 'name'
        response = app.test_client().get('/contract/1')
        data = response.get_json()
        assert "id" in data
        assert "name" in data

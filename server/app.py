from flask import Flask, jsonify, request
from server.data_store import get_all_items, get_item, add_item, update_item, delete_item

# Initialize the Flask application
app = Flask(__name__)

# Sample in-memory contracts for testing contract routes
contracts = [
    {"id": 1, "name": "Sample Contract"},
    {"id": 2, "name": "Another Contract"}
]

# -----------------------------------
# Contract routes for testing
# -----------------------------------

@app.route("/contract/<int:contract_id>")
def get_contract(contract_id):
    # Return a contract by its ID
    # If the contract does not exist, return a 404 error
    contract = next((c for c in contracts if c["id"] == contract_id), None)
    if contract:
        return jsonify(contract)
    return jsonify({"error": "Contract not found"}), 404

# -----------------------------------
# Inventory routes
# -----------------------------------

@app.route("/inventory", methods=["GET"])
def list_inventory():
    # Return a list of all inventory items
    items = get_all_items()
    return jsonify(items), 200

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):
    # Return a single inventory item by its ID
    item = get_item(item_id)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory", methods=["POST"])
def create_inventory_item():
    # Add a new inventory item from JSON data in the request
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    item = add_item(data)
    return jsonify(item), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory_item(item_id):
    # Update an existing inventory item using JSON data in the request
    data = request.get_json()
    if not data:
        return jsonify({"error": "No data provided"}), 400
    updated = update_item(item_id, data)
    if updated:
        return jsonify(updated), 200
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):
    # Delete an inventory item by ID
    deleted = delete_item(item_id)
    if deleted:
        return jsonify({"message": "Item deleted"}), 200
    return jsonify({"error": "Item not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)

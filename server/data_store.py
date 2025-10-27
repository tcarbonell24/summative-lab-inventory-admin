# In-memory list to store inventory items
# This acts as a simple database for testing
inventory = [
    {"id": 1, "name": "Sample Almond Milk", "price": 3.5, "stock": 10}
]

# -----------------------------------
# Functions to manage inventory
# -----------------------------------

def get_all_items():
    # Return the full list of inventory items
    return inventory

def get_item(item_id):
    # Return a single item by its ID
    # If the item is not found, return None
    return next((item for item in inventory if item["id"] == item_id), None)

def add_item(item_data):
    # Add a new item to the inventory
    # Assign a new ID automatically based on the current highest ID
    new_id = max([item["id"] for item in inventory], default=0) + 1
    item_data["id"] = new_id
    inventory.append(item_data)
    return item_data

def update_item(item_id, update_data):
    # Update an existing inventory item by ID
    # Only updates the fields provided in update_data
    item = get_item(item_id)
    if item:
        item.update(update_data)
        return item
    return None

def delete_item(item_id):
    # Delete an inventory item by ID
    # Returns True if deleted successfully, otherwise False
    item = get_item(item_id)
    if item:
        inventory.remove(item)
        return True
    return False

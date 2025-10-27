import argparse
import requests

# Base URL for the inventory API
BASE = "http://127.0.0.1:5000/inventory"

# -----------------------------------
# CLI functions
# -----------------------------------

def list_items(args):
    # List all items in the inventory
    try:
        r = requests.get(BASE)
        r.raise_for_status()
        items = r.json()
        for item in items:
            print(f"{item['id']}: {item['name']} — ${item['price']} (stock: {item['stock']})")
    except requests.RequestException:
        print("Error: Could not fetch inventory items.")

def fetch_by_barcode(args):
    # Fetch product data from OpenFoodFacts using a barcode
    from server.openfoodfacts import fetch_product_by_barcode
    product = fetch_product_by_barcode(args.barcode)
    if product:
        print("Found:", product)
    else:
        print("Product not found or API error.")

def fetch_by_name(args):
    # Fetch product data from OpenFoodFacts using a product name
    from server.openfoodfacts import fetch_product_by_name
    product = fetch_product_by_name(args.name)
    if product:
        print("Found:", product)
    else:
        print("Product not found or API error.")

def add_item(args):
    # Add a new item manually to the inventory
    data = {"name": args.name, "price": args.price, "stock": args.stock}
    try:
        r = requests.post(BASE, json=data)
        r.raise_for_status()
        print("Item added:", r.json())
    except requests.RequestException:
        print("Error: Could not add item.")

def delete_item(args):
    # Delete an item from the inventory by its ID
    try:
        r = requests.delete(f"{BASE}/{args.id}")
        r.raise_for_status()
        print(r.json())
    except requests.RequestException:
        print("Error: Could not delete item.")

def add_from_barcode(args):
    # Fetch a product by barcode from the API and add it to inventory
    from server.openfoodfacts import fetch_product_by_barcode
    product_data = fetch_product_by_barcode(args.barcode)
    if not product_data or "product" not in product_data:
        print("Product not found or API error.")
        return
    product = product_data["product"]
    name = product.get("product_name", "Unknown Product")
    # Use manual price/stock if provided, otherwise default values
    price = args.price if args.price is not None else 1.0
    stock = args.stock if args.stock is not None else 10
    data = {"name": name, "price": price, "stock": stock}
    try:
        r = requests.post(BASE, json=data)
        r.raise_for_status()
        print("Product added to inventory:", r.json())
    except requests.RequestException:
        print("Error: Could not add product to inventory.")

def add_from_name(args):
    # Fetch a product by name from the API and add it to inventory
    from server.openfoodfacts import fetch_product_by_name
    product_data = fetch_product_by_name(args.name)
    if not product_data or "products" not in product_data or len(product_data["products"]) == 0:
        print("Product not found or API error.")
        return
    # Use exactly the name the user typed
    name = args.name
    # Use manual price/stock if provided, otherwise default values
    price = args.price if args.price is not None else 1.0
    stock = args.stock if args.stock is not None else 10
    data = {"name": name, "price": price, "stock": stock}
    try:
        r = requests.post(BASE, json=data)
        r.raise_for_status()
        print("Product added to inventory:", r.json())
    except requests.RequestException:
        print("Error: Could not add product to inventory.")

def update_item_cli(args):
    # Update an existing inventory item by ID
    data = {}
    if args.price is not None:
        data["price"] = args.price
    if args.stock is not None:
        data["stock"] = args.stock
    if not data:
        print("Nothing to update. Provide --price or --stock.")
        return
    try:
        r = requests.patch(f"{BASE}/{args.id}", json=data)
        r.raise_for_status()
        print("Item updated:", r.json())
    except requests.RequestException:
        print("Error: Could not update item.")

# -----------------------------------
# CLI argument parser
# -----------------------------------

parser = argparse.ArgumentParser(description="Inventory CLI")
subparsers = parser.add_subparsers(help="Commands")

# List all inventory items
parser_list = subparsers.add_parser("list", help="List all inventory items")
parser_list.set_defaults(func=list_items)

# Add an item manually
parser_add = subparsers.add_parser("add", help="Add a new inventory item manually")
parser_add.add_argument("--name", required=True)
parser_add.add_argument("--price", type=float, required=True)
parser_add.add_argument("--stock", type=int, required=True)
parser_add.set_defaults(func=add_item)

# Delete an item by ID
parser_delete = subparsers.add_parser("delete", help="Delete an inventory item by ID")
parser_delete.add_argument("--id", type=int, required=True)
parser_delete.set_defaults(func=delete_item)

# Fetch a product by barcode
parser_fetch_barcode = subparsers.add_parser("fetch-barcode", help="Fetch product by barcode")
parser_fetch_barcode.add_argument("--barcode", required=True)
parser_fetch_barcode.set_defaults(func=fetch_by_barcode)

# Fetch a product by name
parser_fetch_name = subparsers.add_parser("fetch-name", help="Fetch product by name")
parser_fetch_name.add_argument("--name", required=True)
parser_fetch_name.set_defaults(func=fetch_by_name)

# Add product from barcode
parser_add_barcode = subparsers.add_parser("add-from-barcode", help="Fetch product by barcode and add")
parser_add_barcode.add_argument("--barcode", required=True)
parser_add_barcode.add_argument("--price", type=float, help="Set a price manually (optional)")
parser_add_barcode.add_argument("--stock", type=int, help="Set stock quantity manually (optional)")
parser_add_barcode.set_defaults(func=add_from_barcode)

# Add product from name
parser_add_name = subparsers.add_parser("add-from-name", help="Fetch product by name and add to inventory")
parser_add_name.add_argument("--name", required=True)
parser_add_name.add_argument("--price", type=float, help="Set a price manually (optional)")
parser_add_name.add_argument("--stock", type=int, help="Set stock quantity manually (optional)")
parser_add_name.set_defaults(func=add_from_name)

# Update an existing item
parser_update = subparsers.add_parser("update", help="Update an inventory item by ID")
parser_update.add_argument("--id", type=int, required=True)
parser_update.add_argument("--price", type=float)
parser_update.add_argument("--stock", type=int)
parser_update.set_defaults(func=update_item_cli)


if __name__ == "__main__":
    args = parser.parse_args()
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

# Inventory Admin CLI and API

This project is a simple inventory management system with a Flask backend and a command-line interface (CLI) for managing products. It supports basic CRUD operations and integration with the OpenFoodFacts API.

# Features

- List inventory items
- Add items manually
- Add items from OpenFoodFacts by barcode
- Add items from OpenFoodFacts by product name
- Update item price or stock
- Delete items
- Test coverage for API routes and OpenFoodFacts integration

# Installation

1. Clone the repository:
   git clone <repo-url>
2. Navigate to the project folder:
   cd inventory-admin
3. Install dependencies:
   pip install -r requirements.txt

# Usage

Start the Flask API server:
python server/app.py

Run the CLI commands from the project root:
- python cli/cli.py list
- python cli/cli.py add --name "Orange juice" --price 1.5 --stock 50
- python cli/cli.py delete --id 1
- python cli/cli.py fetch-barcode --barcode 0016000275331
- python cli/cli.py add-from-barcode --barcode 0016000275331 --price 2.0 --stock 20
- python cli/cli.py add-from-name --name "Coca Cola" --price 2.5 --stock 30
- python cli/cli.py update --id 2 --price 2.25 --stock 25
 
Or from the CLI folder:
- python cli.py list
- python cli.py add --name "Orange juice" --price 1.5 --stock 50
- python cli.py delete --id 1
- python cli.py fetch-barcode --barcode 0016000275331
- python cli.py add-from-barcode --barcode 0016000275331 --price 2.0 --stock 20
- python cli.py add-from-name --name "Coca Cola" --price 2.5 --stock 30
- python cli.py update --id 2 --price 2.25 --stock 25

# Running Tests

Set the PYTHONPATH to the inventory-admin folder if needed:  
$env:PYTHONPATH = "$PWD/inventory-admin"

Run pytest:
python -m pytest inventory-admin

This will run the unit tests for Flask routes and OpenFoodFacts API integration.

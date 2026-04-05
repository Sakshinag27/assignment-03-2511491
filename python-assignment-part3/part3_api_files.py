# Task 1 — File Read & Write Basics
# Part A - Write

lines = [
    "Topic 1: Variables store data. Python is dynamically typed.\n",
    "Topic 2: Lists are ordered and mutable.\n",
    "Topic 3: Dictionaries store key-value pairs.\n",
    "Topic 4: Loops automate repetitive tasks.\n",
    "Topic 5: Exception handling prevents crashes.\n"
]

#1 Write in python notes
with open("python-assignment-part3/python_notes.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

print("File written successfully.")

#2 Append in python notes
with open("python-assignment-part3/python_notes.txt", "a", encoding="utf-8") as file:
    file.write("Topic 6: Dynamic file update.\n")
    file.write("Topic 7: Append in existing file.\n")

print("Lines appended.")

# Part B - Read

with open("python-assignment-part3/python_notes.txt", "r", encoding="utf-8") as file:
    all_lines = file.readlines()

#1 Print each line with proper numbering
for i, line in enumerate(all_lines, start=1):
    print(f"{i}. {line.strip()}")

#2 Count and print total number of lines
print(f"Total number of lines: {len(all_lines)}")

#3 Keyword search
keyword = input("\nEnter keyword to search: ").lower()

found = False
for line in all_lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No matching lines found.")


#Task 2 — API Integration
import requests

url = "https://dummyjson.com/products?limit=20"

# Step 1 — Fetch and Display Products:
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    products = data["products"]

    print("\n------------- Product List -------------")
    print("ID | Title\t | Category\t | Price\t | Rating")
    print("---|-------------|---------------|---------------|-------")

    for p in products:
        print(f"{p['id']}  | {p['title']} | {p['category']} | ${p['price']} | {p['rating']}")

# Step 2 — Filter and Sort:
# Filter only those with a rating ≥ 4.5
filtered = [p for p in products if p['rating'] >= 4.5]

def get_price(product):
    return product['price']

# Sort by price in descending order
sorted_products = sorted(filtered, key=get_price, reverse=True)

# Print sorted list with rating >= 4.5 and price in descending order
print("\nSorted List with rating >= 4.5: ")
for p in sorted_products:    
    print(f"{p['title']} - Price: ${p['price']} & Rating: {p['rating']}")

# Step 3 — Search by Category:
url_laptops = "https://dummyjson.com/products/category/laptops"
response = requests.get(url_laptops)

if response.status_code == 200:
    data = response.json()
    laptops = data["products"]

    print("\n---- Laptops ----")
    for p in laptops:
        print(f"{p['title']} - Price: ${p['price']}")

else:
    print("No Laptops Found")

# Step 4 — POST Request (Simulated):
post_url = "https://dummyjson.com/products/add"

new_product = {
  "title": "My Custom Product",
  "price": 999,
  "category": "electronics",
  "description": "A product I created via API"
}

response = requests.post(post_url, json = new_product)

print("\n---- POST Response ----")
print(response.json())


# Task 3 — Exception Handling
# Part A — Guarded Calculator

def safe_divide(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

# Test
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))

# Part B — Guarded File Reader
def read_file_safe(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

# Test
print(read_file_safe("python-assignment-part3/python_notes.txt"))
print(read_file_safe("python-assignment-part3/ghost_file.txt"))

# Part C — Robust API Calls

def fetch_products():
    try:
        response = requests.get("https://dummyjson.com/products?limit=10", timeout=5)
        return response.json()
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)

def add_product():
    try:
        post_url = "https://dummyjson.com/products/add"
        new_product = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
        }

        response = requests.post(post_url, json=new_product, timeout=5)
        return response.json()
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)

print("Fetch Product: ", fetch_products())
print("Add Product: ", add_product())

# Part D — Input Validation Loop:
while True:
    input_text = input("\nEnter a product ID to look up (1–100), or 'quit' to exit: ")

    if input_text.lower() == "quit":
        break

    if not input_text.isdigit():
        print("Invalid input. Please enter a number.")
        continue

    id = int(input_text)
    if id < 1 or id > 100:
        print("Please enter a number between 1 and 100")
        continue

    try:
        response = requests.get(f"https://dummyjson.com/products/{id}", timeout=5)

        if response.status_code == 404:
            print("Product not found.")
        elif response.status_code == 200:
            data = response.json()
            print(f"Title: {data['title']} & Price: ${data['price']}")
    
    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error: ", e)


# Task 4 — Logging to File
from datetime import datetime

# Logger function
def log_error(function_name, error_type, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open("python-assignment-part3/error_log.txt", "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] ERROR in {function_name}: {error_type} - {message}\n")

# Trigger a connection error
def fetch_products():
    try:
        response = requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
    except requests.exceptions.ConnectionError as e:
        log_error("fetch_products", "Connection Error", str(e))

# Trigger HTTP error
def search_product(product_id):
    try:
        response = requests.get(f"https://dummyjson.com/products/{product_id}", timeout=5)

        if response.status_code != 200:
            log_error("search_product", "HTTP Error", f"{response.status_code} not found for product ID {product_id}")

    except Exception as e:
        log_error("search_product", "Excpetion", str(e))

fetch_products()
search_product(9999)

# Read and print the full contents of error_log.txt
print("\n------ Error Log Contents ------")
with open("python-assignment-part3/error_log.txt", "r", encoding="utf-8") as file:
    print(file.read())
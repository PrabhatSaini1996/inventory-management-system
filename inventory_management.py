
import pandas as pd
import json
import os

file = "Inventory_Management_100_Rows.xlsx"
json_file = "inventory_data.json"

if os.path.exists(json_file):
    data = pd.read_json(json_file)
else:
    data = pd.read_excel(file)

def save_data():
    data.to_json(json_file, orient="records", indent=4)
    print("Data Saved Successfully!")

def view_products():
    print(data.to_string(index=False))

def search_product():
    product_id = input("Enter Product ID: ").upper()
    product = data[data["Product ID"] == product_id]
    if not product.empty:
        print(product.to_string(index=False))
    else:
        print("Product Not Found!")

def add_product():
    global data
    product_id = input("Product ID: ").upper()
    if product_id in data["Product ID"].values:
        print("Product Already Exists!")
        return

    name = input("Product Name: ")
    category = input("Category: ")
    quantity = int(input("Quantity: "))
    purchase = float(input("Purchase Price: "))
    selling = float(input("Selling Price: "))
    supplier = input("Supplier: ")

    new_product = {
        "Product ID": product_id,
        "Product Name": name,
        "Category": category,
        "Quantity": quantity,
        "Purchase Price (₹)": purchase,
        "Selling Price (₹)": selling,
        "Supplier": supplier,
        "Stock Value (₹)": quantity * purchase
    }

    data.loc[len(data)] = new_product
    save_data()
    print("Product Added Successfully!")

def update_product():
    global data
    product_id = input("Enter Product ID: ").upper()
    product = data[data["Product ID"] == product_id]

    if product.empty:
        print("Product Not Found!")
        return

    print(product.to_string(index=False))
    index = product.index[0]
    print("1. Quantity  2. Purchase Price  3. Selling Price")

    choice = input("Select Field: ")

    if choice == "1":
        data.loc[index, "Quantity"] = int(input("New Quantity: "))
    elif choice == "2":
        data.loc[index, "Purchase Price (₹)"] = float(input("New Price: "))
    elif choice == "3":
        data.loc[index, "Selling Price (₹)"] = float(input("New Price: "))
    else:
        print("Invalid Choice!")
        return

    data.loc[index, "Stock Value (₹)"] = (
        data.loc[index, "Quantity"] * data.loc[index, "Purchase Price (₹)"]
    )
    save_data()
    print("Product Updated Successfully!")

def delete_product():
    global data
    product_id = input("Enter Product ID: ").upper()
    product = data[data["Product ID"] == product_id]

    if product.empty:
        print("Product Not Found!")
        return

    data = data.drop(product.index).reset_index(drop=True)
    save_data()
    print("Product Deleted Successfully!")

def low_stock():
    products = data[data["Quantity"] <= 5]
    print(products.to_string(index=False))
    print("Low Stock Products:", len(products))

def inventory_summary():
    print("Total Products:", len(data))
    print("Total Quantity:", data["Quantity"].sum())
    print("Total Inventory Value: ₹", data["Stock Value (₹)"].sum())

while True:
    print("\n===== INVENTORY MANAGEMENT SYSTEM =====")
    print("1. View Products")
    print("2. Search Product")
    print("3. Add Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Low Stock Report")
    print("7. Inventory Summary")
    print("8. Save Data & Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        view_products()
    elif choice == "2":
        search_product()
    elif choice == "3":
        add_product()
    elif choice == "4":
        update_product()
    elif choice == "5":
        delete_product()
    elif choice == "6":
        low_stock()
    elif choice == "7":
        inventory_summary()
    elif choice == "8":
        save_data()
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")

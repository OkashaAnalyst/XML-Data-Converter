import xml.etree.ElementTree as ET
import csv

tree = ET.parse("products.xml")
root = tree.getroot()

with open("products.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Category", "Price", "Quantity"])

    for product in root.findall("product"):
        name = product.find("name").text
        category = product.find("category").text
        price = product.find("price").text
        quantity = product.find("quantity").text

        writer.writerow([name, category, price, quantity])

print("Data converted successfully!")
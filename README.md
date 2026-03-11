# XML Data Converter – Python Project

## 🏷 Project Overview

This project demonstrates how to **parse XML data** and convert it into **CSV format** using **Python**.  
It is designed to prepare structured data for **data analysis** in tools like **Excel** or **Power BI**.

---

## 💡 Features

- Reads XML data from `products.xml`.
- Extracts key fields: `Name`, `Category`, `Price`, `Quantity`.
- Converts data into a clean CSV file `products.csv`.
- Easy to extend for larger XML datasets or more fields.

---

## 🛠 Technologies Used

- **Python** – for parsing XML and writing CSV files
- **XML** – for structured data storage
- **CSV** – for easy data analysis in Excel/Power BI

---

## 📂 Project Structure

XML-Data-Converter/
│
├── products.xml # Sample XML data
├── convert_xml_to_csv.py # Python script to convert XML to CSV
├── products.csv # Output CSV file
└── README.md # Project documentation

---

## ⚙ How to Run

1. Clone the repository or download the files.
2. Make sure you have **Python 3.x** installed.
3. Open a terminal and navigate to the project folder.
4. Run the script:

```bash
python convert_xml_to_csv.py

After running, check the products.csv file for the output.

📊 Sample Output
Name,Category,Price,Quantity
Laptop,Electronics,15000,5
Phone,Electronics,8000,10
Headphones,Accessories,500,20
🎯 Learning Outcomes

How to parse XML data with Python.

How to write data into CSV files.

Prepping datasets for data analysis in Excel or Power BI.

Understanding structured data flow from XML → CSV → Analysis.
```

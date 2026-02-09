import pandas as pd
import json
import os

# Check if we're in the right place
print("Current directory:", os.getcwd())

# Check if our data file exists
data_path = "data/sales.csv"
if os.path.exists(data_path):
    print(f"✅ Found {data_path}")
else:
    print(f"❌ Cannot find {data_path}")
    print("Make sure you're running from the sales-analysis folder!")


if os.path.exists("../data/Kyoto_weather.csv"):
    print(f"✅ Found ./data/Kyoto_weather.csv")

#################################################


# Read the CSV file
df = pd.read_csv('data/sales.csv')
# df is a text/data structure we use to save - operate with the csv file
# if origin file was xls or json you may use read_json or read_xls
print("CSV Data:")
print(df)
print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")
# shape method provides the dimensions of the table / data structure

# Quick operation: calculate total for each row
df['total'] = df['quantity'] * df['price']
# we are adding a new column with totals
print("\nWith totals:")
print(df)

# Create output directory
os.makedirs('output', exist_ok=True)

# Save as different formats
# 1. JSON format (good for web APIs)
df.to_json('output/sales_data.json', orient='records', indent=2)
# converting original csv file into json with total column added

# 2. Excel format (good for sharing)
df.to_excel('output/sales_data.xlsx', index=False)
# converting to Excel

# 3. Updated CSV (with our new total column)
df.to_csv('output/sales_with_totals.csv', index=False)

print("\nFiles saved:")
print("- output/sales_data.json")
print("- output/sales_data.xlsx") 
print("- output/sales_with_totals.csv")
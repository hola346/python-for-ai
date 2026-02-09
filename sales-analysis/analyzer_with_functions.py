import pandas as pd
import json
import os
import helper

# Read the CSV file
df = pd.read_csv('data/sales.csv')
# df is a text/data structure we use to save - operate with the csv file
# if origin file was xls or json you may use read_json or read_xls
print("CSV Data:")
print(df)
helper.df_shape(df.shape[0],df.shape[1])
#print(f"\nShape: {df.shape[0]} rows, {df.shape[1]} columns")
# shape method provides the dimensions of the table / data structure

# Quick operation: calculate total for each row
df['total']=helper.calculate_total(df['quantity'],df['price'])
##print(f"{df['product']}: {helper.format_currency(df['total'])}")


#df['total'] = df['quantity'] * df['price']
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

################################

# another way to do it:
# Read data
df = pd.read_csv('data/sales.csv')

# Calculate total for each row
totals = []
for index, row in df.iterrows():
    total = helper.calculate_total(row['quantity'], row['price'])
    totals.append(total)
# Creating an Array which stores total=quantity*price for each row

# Add totals to our data
df['total'] = totals
print(df)
#adds - appends array Totals to our df - table.

# Display with formatted totals
print("Sales Data:")
for index, row in df.iterrows():
    formatted_total = helper.format_currency(row['total'])
    print(f"{row['product']}: {formatted_total}")
# does not append to the table, but instead prints formated totals

# Show grand total
grand_total = df['total'].sum()
formatted_grand_total = helper.format_currency(grand_total)
print(f"\nGrand Total: {formatted_grand_total}")

try:
    111110/0

except:
    print("hello")

#ensures if the try is incorrect or wrong, code below will be processed
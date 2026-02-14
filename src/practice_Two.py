import pandas as pd
import os

basic_processed_data = pd.read_csv(r'processed_data.txt')
df= pd.DataFrame(basic_processed_data)
""" 
Challenge 1: Data Normalization (Cleaning)
 In your raw data, the product T1003 is " Mechanical Keyboard " (with spaces) and 
 T1007 is"Mechanical Keyboard" (no spaces).
Question: How would you ensure that all product_name entries are trimmed of extra spaces and converted
 to Uppercase so that they group together correctly in future analysis?
"""
# .str.uppper()
# .str.title() will update first letter as uppercase not all the letters 
df['product_name'] = df['product_name'].str.strip().str.title()

"""# Challenge 2: Schema Enforcement (Validation)
Sometimes data is so broken it shouldn't be processed. After you run your "median fill" logic, 
 some rows might still have a NaN in quantity (like if a product is completely new and has no median).

# Question: Write a step that drops (removes) any row where quantity is still null and
  prints a message saying: "Removed X rows due to missing quantity."
"""

x =df['quantity'].isna().sum() #counting the number of row that has nan in it 
df=df.dropna(subset='quantity') #subset it will only select eh paticular column as we assing to df
print(f"Removed {x} rows due to missing quantity.")

"""# Challenge 3: Computed Columns (Business Logic)
# The Finance team needs to know the total tax for each sale for GST reporting.
# Question: Create two new columns:
# line_total: (price * quantity)
# tax_amount: (line_total * 0.18) — assuming a 18% GST rate."""

df['tax_amount'] = (df['price']*df['quantity']*0.18).where((df['price']>0) & (df['quantity']>0),0 )
df.to_csv(r'..\data\processed_TwoData.txt',index=False)
print('data loaded')
"""# Challenge 4: Error Handling (Reliability)
# If someone accidentally deletes the raw_data.txt file, your script will currently crash with a 
# FileNotFoundError.
# Question: How can you wrap your pd.read_csv() code in a try...except block to print a user-friendly message 
# like "Error: Input file is missing, please check the data folder" instead of crashing?"""
path =r'raw_data.txt'
try:
   dataframe= pd.read_csv(path)
except FileNotFoundError :
    print(f"file is not there {path}")
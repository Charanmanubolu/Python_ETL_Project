import pandas as pd
import os

file_path = r"C:\Users\CHARAN\OneDrive\Documents\Custom Office Templates\pythonL\python_etl_project\data\raw_data.txt"
data = pd.read_csv(file_path)
raw_data= pd.DataFrame(data)
# print(raw_data)

### Requirements:

# 1. **Handle Missing Values**
#    - Identify rows with `NaN` (Null) values in the `price` and `quantity` columns.
#    - **Action**: Fill missing prices with the **median price** of that specific **product category**.

row_nan_price= raw_data[raw_data['price'].isna()]
# print(row_nan_price)

row_nan_quantiy = raw_data[raw_data['quantity'].isna()]
# print(row_nan_quantiy)

grouby= raw_data.groupby('product_name').agg({'price':'median'})
# print(grouby)
# Now, fill NaNs using transform
raw_data['price'] = raw_data.groupby('product_name')['price'].transform(
    lambda x: x.fillna(x.median())
)

raw_data['price'] = raw_data['price'].fillna(raw_data.groupby('product_name')['price'].transform('median'))

# print("\nDataFrame after filling price NaNs:")
# print(raw_data)
# 2. **Date Uniformity**
#    - Current data mixes formats (e.g., `2026-01-01` and `06-01-2026`).
#    - **Action**: Convert the `sale_date` column to a standard **datetime** object.

raw_data['sale_date'] = pd.to_datetime(raw_data['sale_date'], format='mixed', dayfirst=True)
# print(raw_data)
# 3. **Location Normalization**
#    - Ensure store locations are consistent.
#    - **Action**: If a location is recorded as **"Vizag"**, change it to **"Visakhapatnam"**.


def VizagToVisakhapatnam (param1) :
    try :
        if param1 == "Vizag" :
            return "Visakhapatanam"
        else :
          return param1
    except Exception as e:
        return str(e)
   
    
raw_data['store_location'] = raw_data['store_location'].apply(VizagToVisakhapatnam)


file_path = 'processed_data.txt'
raw_data.to_csv(file_path, index=False, encoding='utf-8')

print("export completed")
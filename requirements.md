# Retail Sales Data Processing Pipeline

## Scenario 1: Data Cleaning & Standardization (The "Clean" Phase)

Real-world data is often "dirty." Before analysis, it must be consistent and error-free.

### Requirements:

1. **Handle Missing Values**
   - Identify rows with `NaN` (Null) values in the `price` and `quantity` columns.
   - **Action**: Fill missing prices with the **median price** of that specific **product category**.

2. **Date Uniformity**
   - Current data mixes formats (e.g., `2026-01-01` and `06-01-2026`).
   - **Action**: Convert the `sale_date` column to a standard **datetime** object.

3. **Location Normalization**
   - Ensure store locations are consistent.
   - **Action**: If a location is recorded as **"Vizag"**, change it to **"Visakhapatnam"**.

---

## Scenario 2: Business Intelligence (The "Transform" Phase)

Once the data is clean, transform it into useful business insights.

### Requirements:

1. **Revenue Calculation**
   - Create a new calculated column named **`total_revenue`**.
   - **Formula**:  
     `total_revenue = price × quantity`

2. **City Performance Summary**
   - Group the data by **`store_location`**.
   - Calculate the following aggregated metrics for each city:
     - Sum of **`total_revenue`**
     - Total count of transactions (number of rows)

3. **Performance Ranking**
   - Sort the resulting table so the city with the **highest revenue** appears at the top.

---

## Scenario 3: Target Marketing (The "Load" Phase)

Push specific subsets of data to different departments.

### Requirements:

1. **High-Value Filter**
   - Filter the dataset for **"High-Value"** transactions where  
     **`total_revenue > 1000`** (₹1,000)

2. **Regional Focus**
   - Narrow the list to only include stores located in:
     - **Nellore**
     - **Guntur**

3. **File Export**
   - Save the filtered list into a new file inside the `data/` folder.
   - **File Name**: `high_value_sales.csv`
   - **Constraint**: Do **not** include the index numbers in the final CSV file.

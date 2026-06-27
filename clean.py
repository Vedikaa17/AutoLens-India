import pandas as pd

data_path = r"C:\Users\User\Desktop\DarkCart\data"

# Load datasets
df_cars = pd.read_csv(data_path + r"\final_cars_dataset.csv")
df_sales = pd.read_excel(data_path + r"\Car Sales in India - 2024.xlsx")

# Clean cars dataset
df_cars['Safety_Stars'].fillna(df_cars['Safety_Stars'].median(), inplace=True)
df_cars['Mileage_kmpl'].fillna(df_cars['Mileage_kmpl'].median(), inplace=True)
df_cars['Power_BHP'].fillna(df_cars['Power_BHP'].median(), inplace=True)
df_cars['Sales_FY2024'].fillna(0, inplace=True)

# Add income segment column
def income_segment(price):
    if price <= 8:
        return "Budget (Below 8L)"
    elif price <= 15:
        return "Middle Class (8-15L)"
    elif price <= 30:
        return "Upper Middle (15-30L)"
    else:
        return "Premium/Rich (30L+)"

df_cars['Income_Segment'] = df_cars['Price_Lakhs'].apply(income_segment)

# Clean sales dataset
df_sales['June'].fillna(0, inplace=True)
df_sales.columns = df_sales.columns.str.strip()

# Save cleaned files
df_cars.to_csv(data_path + r"\cleaned_cars.csv", index=False)
df_sales.to_csv(data_path + r"\cleaned_sales.csv", index=False)

print("✅ Cars Dataset Cleaned!")
print(df_cars[['Brand', 'Car_Name', 'Price_Lakhs', 'Income_Segment']].head(10))
print("\n✅ Sales Dataset Cleaned!")
print(df_sales[['Make', 'Model', 'Total', 'Segment', 'Body Type']].head(5))
print("\n✅ Both files saved in data folder!")
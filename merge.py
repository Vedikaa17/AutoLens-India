import pandas as pd

data_path = r"C:\Users\User\Desktop\DarkCart\data"

# Load cleaned datasets
df_cars = pd.read_csv(data_path + r"\cleaned_cars.csv")
df_sales = pd.read_csv(data_path + r"\cleaned_sales.csv")

# Keep only best selling car per brand
df_cars_best = df_cars.sort_values('Sales_FY2024', ascending=False)
df_cars_best = df_cars_best.drop_duplicates(subset='Brand', keep='first')
df_cars_best = df_cars_best.rename(columns={'Brand': 'Make'})

# Merge on Make
df_merged = pd.merge(df_sales, df_cars_best, on='Make', how='left')

# Add Age Group column
def age_group(segment):
    if segment == "Budget (Below 8L)":
        return "Young (22-30 yrs)"
    elif segment == "Middle Class (8-15L)":
        return "Mid Age (28-40 yrs)"
    elif segment == "Upper Middle (15-30L)":
        return "Established (35-50 yrs)"
    else:
        return "Senior/HNI (40+ yrs)"

df_merged['Target_Age_Group'] = df_merged['Income_Segment'].apply(age_group)

# Save final dataset
df_merged.to_csv(data_path + r"\autolens_final.csv", index=False)

print("✅ Final Dataset Ready!")
print("Shape:", df_merged.shape)
print(df_merged[['Make', 'Model', 'Total', 'Price_Lakhs', 'Income_Segment', 'Target_Age_Group']].head(10))
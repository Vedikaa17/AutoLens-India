import pandas as pd
import os

data_path = r"C:\Users\User\Desktop\DarkCart\data"

print("=== FILES IN DATA FOLDER ===")
for file in os.listdir(data_path):
    print(file)

print("\n=== CAR SALES DATASET ===")
df1 = pd.read_csv(data_path + r"\final_cars_dataset.csv")
print("Shape:", df1.shape)
print("Columns:", df1.columns.tolist())
print(df1.head(3))
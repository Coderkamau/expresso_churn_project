# -- coding: utf-8 --
import sys
sys.stdout.reconfigure(encoding='utf-8')
import pandas as pd

# Read your dataset from the Downloads folder
df = pd.read_csv(r"C:\Users\michael\Downloads\Expresso_churn_dataset.csv", encoding="latin1")

print("\n Column names in your dataset:\n")
print(df.columns.tolist())
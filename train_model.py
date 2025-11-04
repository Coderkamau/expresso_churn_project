import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import pickle
import time
from tqdm import tqdm

print("Starting model training...")

# Load dataset
print(" Loading dataset...")
df = pd.read_csv("C:\\Users\\michael\\Downloads\\Expresso_churn_dataset.csv", encoding="latin1")
time.sleep(1)

# Show dataset info
print(f"Loaded dataset with {df.shape[0]} rows and {df.shape[1]} columns")

# Drop unnecessary columns
df = df.drop(columns=['user_id'], errors='ignore')

# Define features (X) and target (y)
X = df.drop(columns=['CHURN'])
y = df['CHURN']

# Fill missing values and convert to numeric
X = X.fillna(0)
X = pd.get_dummies(X)

# Split into train/test
print("Splitting dataset into train/test sets...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
time.sleep(1)

# Train model with progress simulation
print("Training model...")
for i in tqdm(range(5), desc="Training progress"):
    time.sleep(0.5)

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)

# Save model
print("Saving model as expresso_model.pkl ...")
with open("expresso_model.pkl", "wb") as f:
    pickle.dump(model, f)
time.sleep(1)

print("Model trained and saved successfully!")
print("Training started...")

from database import get_connection
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
import pickle

# Connect to database
conn = get_connection()

# Get sales data directly from database
df = pd.read_sql("SELECT sale_date, quantity, unit_price, total_amount AS total_sales FROM sales ORDER BY sale_date", conn)

conn.close()

# Data Preprocessing
df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

# Convert numeric columns
numeric_columns = ["quantity", "unit_price", "total_sales"]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# Remove missing and duplicate values
df = df.dropna()
df = df.drop_duplicates()

# Remove invalid sales records
df = df[
    (df["quantity"] > 0) &
    (df["unit_price"] > 0) &
    (df["total_sales"] >= 0)
]

if df.empty:
    raise ValueError("No valid sales data available!")

# Extract day from sale date
df["day"] = df["sale_date"].dt.day

# Select features and target
X = df[["day", "quantity", "unit_price"]]
y = df["total_sales"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data preprocessing completed!")
print("Clean data rows:", len(df))

# Train model
model = LinearRegression()
print("X_train shape:", X_train.shape)
print("y_train shape:", y_train.shape)
print("X_train:")
print(X_train)
print("y_train:")
print(y_train)
model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)
mae = mean_absolute_error(y_test, predictions)
print("Actual values:", list(y_test))
print("Predicted values:", list(predictions))
print("Model trained successfully!")
print("Mean Absolute Error:", mae)
with open("model_metrics.pkl", "wb") as file:
    pickle.dump({"mae": mae}, file)
# Save model
with open("sales_model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Saved MAE:", mae)
print("Model saved successfully!")

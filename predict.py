import pickle
import pandas as pd

# Load the trained model
with open("sales_model.pkl", "rb") as file:
    model = pickle.load(file)

# Enter new sale information
new_sale = pd.DataFrame([{
    "day": 15,
    "quantity": 10,
    "unit_price": 500
}])

# Predict total sales
prediction = model.predict(new_sale)[0]

print("Predicted Sales:", round(prediction, 2))
# Save prediction to database
from database import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id SERIAL PRIMARY KEY,
        prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        predicted_sales NUMERIC(12, 2)
    )
""")
cursor.execute(
    "INSERT INTO predictions (predicted_sales) VALUES (%s)",
    (prediction,)
)

conn.commit()

print("Prediction saved to database successfully!")

cursor.close()
conn.close()



print("Prediction table created successfully!")